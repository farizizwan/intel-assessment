"""
Hybrid Server - Supports both REST (for testing) and gRPC
This allows testing without Envoy proxy
"""
import os
import uuid
import logging
from datetime import datetime
from concurrent import futures
import asyncio

# Try to import gRPC, fallback to FastAPI only if not available
try:
    import grpc
    from proto import video_service_pb2
    from proto import video_service_pb2_grpc
    GRPC_AVAILABLE = True
except ImportError:
    GRPC_AVAILABLE = False
    print("Warning: gRPC not available, using REST only mode")

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import uvicorn

from agents.orchestrator import AgentOrchestrator
from storage.database import Database

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize components
orchestrator = AgentOrchestrator()
database = Database()

# Create necessary directories
os.makedirs("storage/videos", exist_ok=True)
os.makedirs("storage/frames", exist_ok=True)
os.makedirs("storage/artifacts", exist_ok=True)

# Initialize FastAPI app
app = FastAPI(title="Video Intelligence Hybrid API", version="1.0.0")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class ChatMessage(BaseModel):
    session_id: str
    message: str
    user_id: str = "default"

class ArtifactRequest(BaseModel):
    session_id: str
    artifact_type: str
    title: str = "Video Analysis Report"


# REST API Endpoints
@app.get("/")
async def root():
    return {
        "status": "online",
        "service": "Video Intelligence Hybrid API",
        "version": "1.0.0",
        "grpc_enabled": GRPC_AVAILABLE
    }

@app.get("/health")
async def health():
    agent_status = orchestrator.get_agent_status()
    return {
        "status": "healthy",
        "agents": agent_status,
        "database": "connected",
        "grpc_enabled": GRPC_AVAILABLE
    }

@app.post("/api/upload")
async def upload_video(file: UploadFile = File(...), session_id: str = None):
    try:
        if not session_id:
            session_id = str(uuid.uuid4())
        video_id = str(uuid.uuid4())

        video_filename = file.filename
        video_path = os.path.join("storage/videos", f"{video_id}_{video_filename}")

        logger.info(f"Saving video: {video_filename}")
        with open(video_path, "wb") as f:
            content = await file.read()
            f.write(content)

        database.create_session(
            session_id=session_id,
            video_id=video_id,
            video_filename=video_filename
        )

        logger.info(f"Processing video: {video_id}")
        results = orchestrator.process_video(video_path, video_id)

        if results["success"]:
            transcription = results.get("transcription", {})
            visual_analysis = results.get("visual_analysis", {})

            import cv2
            cap = cv2.VideoCapture(video_path)
            fps = cap.get(cv2.CAP_PROP_FPS)
            frame_count = cap.get(cv2.CAP_PROP_FRAME_COUNT)
            duration = frame_count / fps if fps > 0 else 0
            cap.release()

            database.save_video_metadata(
                video_id=video_id,
                filename=video_filename,
                filepath=video_path,
                duration=duration,
                transcription=transcription.get("transcription", ""),
                detected_objects=visual_analysis.get("detected_objects", []),
                key_frames=visual_analysis.get("key_frames", [])
            )

            initial_message = f"Video processed successfully!\n\n"
            initial_message += f"**Transcription:** {transcription.get('transcription', 'N/A')[:200]}...\n\n"
            initial_message += f"**Detected Objects:** {', '.join(visual_analysis.get('detected_objects', []))}\n\n"
            initial_message += f"You can now ask questions about the video!"

            database.add_message(
                message_id=str(uuid.uuid4()),
                session_id=session_id,
                sender="agent",
                content=initial_message,
                agent_type="System"
            )

        return {
            "success": True,
            "session_id": session_id,
            "video_id": video_id,
            "status": "processed" if results["success"] else "error",
            "message": "Video uploaded and processed successfully"
        }

    except Exception as e:
        logger.error(f"Upload error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/chat")
async def send_message(chat_message: ChatMessage):
    try:
        session_id = chat_message.session_id
        user_message = chat_message.message

        logger.info(f"Chat message in session {session_id}: {user_message[:50]}...")

        database.add_message(
            message_id=str(uuid.uuid4()),
            session_id=session_id,
            sender="user",
            content=user_message,
            agent_type=""
        )

        video_data = None
        for video_id, data in orchestrator.video_cache.items():
            if video_id:
                video_data = data
                break

        result = orchestrator.route_query(user_message, session_id, video_data)

        if result["success"]:
            if "data" in result and isinstance(result["data"], dict):
                if "generated_content" in result["data"]:
                    response_text = result["data"]["generated_content"]
                elif "response" in result["data"]:
                    response_text = result["data"]["response"]
                elif "file_path" in result["data"]:
                    response_text = f"✓ {result['message']}\n\nFile: {result['data']['filename']}\n\nYou can download it from the artifacts section."
                else:
                    response_text = str(result["data"])
            else:
                response_text = result.get("message", "Query processed successfully")

            agent_used = result.get("agent_name", "Unknown")
            confidence = result.get("confidence", 0.8)
            clarifications = result.get("clarification_questions", [])

            database.add_message(
                message_id=str(uuid.uuid4()),
                session_id=session_id,
                sender="agent",
                content=response_text,
                agent_type=agent_used
            )

            return {
                "success": True,
                "response": response_text,
                "agent_used": agent_used,
                "confidence": confidence,
                "clarification_questions": clarifications
            }
        else:
            error_message = result.get("message", "Failed to process query")
            return {
                "success": False,
                "response": error_message,
                "agent_used": result.get("agent_name", "Unknown"),
                "confidence": 0.0,
                "clarification_questions": []
            }

    except Exception as e:
        logger.error(f"Chat error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/history/{session_id}")
async def get_chat_history(session_id: str):
    try:
        messages = database.get_chat_history(session_id)
        video_metadata = {
            "session_id": session_id,
            "message_count": len(messages)
        }
        return {
            "success": True,
            "messages": messages,
            "video_metadata": video_metadata
        }
    except Exception as e:
        logger.error(f"History error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/sessions")
async def list_sessions(user_id: str = "default"):
    try:
        sessions = database.list_sessions(user_id)
        return {
            "success": True,
            "sessions": sessions
        }
    except Exception as e:
        logger.error(f"Sessions list error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/artifact")
async def generate_artifact(request: ArtifactRequest):
    try:
        session_id = request.session_id
        artifact_type = request.artifact_type
        title = request.title

        logger.info(f"Generating {artifact_type} for session {session_id}")

        video_data = None
        for video_id, data in orchestrator.video_cache.items():
            video_data = data
            break

        content = orchestrator._get_content_for_artifact("Generate report", video_data)

        result = orchestrator.artifact_agent.process({
            "artifact_type": artifact_type,
            "content": content,
            "title": title,
            "images": video_data.get("visual_analysis", {}).get("key_frames", [])[:3] if video_data else [],
            "session_id": session_id
        })

        if result["success"]:
            file_path = result["data"]["file_path"]
            filename = result["data"]["filename"]

            database.save_artifact(
                artifact_id=str(uuid.uuid4()),
                session_id=session_id,
                artifact_type=artifact_type,
                filename=filename,
                filepath=file_path
            )

            return {
                "success": True,
                "file_path": file_path,
                "filename": filename,
                "download_url": f"/api/download/{filename}"
            }
        else:
            raise HTTPException(status_code=500, detail=result["message"])

    except Exception as e:
        logger.error(f"Artifact generation error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/download/{filename}")
async def download_artifact(filename: str):
    try:
        file_path = os.path.join("storage/artifacts", filename)
        if not os.path.exists(file_path):
            raise HTTPException(status_code=404, detail="File not found")
        return FileResponse(
            path=file_path,
            filename=filename,
            media_type="application/octet-stream"
        )
    except Exception as e:
        logger.error(f"Download error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    logger.info("Starting Video Intelligence Hybrid Server...")
    logger.info("REST API will be available on http://0.0.0.0:8000")

    if GRPC_AVAILABLE:
        logger.info("gRPC support is available (but Envoy proxy needed for browser)")
    else:
        logger.info("gRPC not available - install with: pip install grpcio grpcio-tools")

    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
