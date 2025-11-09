# System Architecture

## Overview

The Video Intelligence App is a fully offline desktop application that uses local AI models to analyze video content. The system follows a multi-agent architecture where specialized agents handle different aspects of video analysis.

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Frontend (React)                        │
│  ┌─────────────┐  ┌─────────────┐  ┌──────────────────┐   │
│  │   Video     │  │    Chat     │  │     Session      │   │
│  │   Upload    │  │  Interface  │  │      List        │   │
│  └─────────────┘  └─────────────┘  └──────────────────┘   │
└─────────────────────────┬───────────────────────────────────┘
                          │ HTTP/REST API
┌─────────────────────────┴───────────────────────────────────┐
│                   Backend (Python/FastAPI)                   │
│  ┌──────────────────────────────────────────────────────┐  │
│  │           Agent Orchestrator (MCP Bus)               │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐ │  │
│  │  │Transcription│  │   Vision    │  │ Generation  │ │  │
│  │  │   Agent     │  │   Agent     │  │   Agent     │ │  │
│  │  └─────────────┘  └─────────────┘  └─────────────┘ │  │
│  │         ┌─────────────┐                             │  │
│  │         │  Artifact   │                             │  │
│  │         │   Agent     │                             │  │
│  │         └─────────────┘                             │  │
│  └──────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              Local Storage (SQLite)                   │  │
│  │  • Sessions  • Messages  • Videos  • Artifacts       │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                          │
┌─────────────────────────┴───────────────────────────────────┐
│                  Local AI Models (Offline)                   │
│  • Whisper (Transcription)                                   │
│  • OpenCV (Vision Processing)                                │
│  • Text Generation (Summarization)                           │
└─────────────────────────────────────────────────────────────┘
```

## Component Details

### Frontend Layer

**Technology Stack:**
- React 18 (UI framework)
- Vite (Build tool)
- Axios (HTTP client)
- React Dropzone (File upload)
- React Markdown (Message rendering)

**Key Components:**

1. **App.jsx** - Main application container
   - Manages global state
   - Routes between upload and chat views
   - Handles session management

2. **VideoUpload.jsx** - Video upload interface
   - Drag-and-drop functionality
   - File validation (type, size)
   - Upload progress tracking
   - Feature showcase

3. **ChatInterface.jsx** - Conversation interface
   - Message display (user/agent)
   - Real-time chat
   - Artifact generation controls
   - Suggestion chips

4. **SessionList.jsx** - Session history
   - Lists previous sessions
   - Session switching
   - Metadata display

### Backend Layer

**Technology Stack:**
- Python 3.9+
- FastAPI (Web framework)
- Uvicorn (ASGI server)
- SQLAlchemy (Database ORM)
- SQLite (Local database)

**API Endpoints:**

```
GET  /                    - Health check
GET  /health              - Detailed system status
POST /api/upload          - Upload and process video
POST /api/chat            - Send chat message
GET  /api/history/{sid}   - Get chat history
GET  /api/sessions        - List all sessions
POST /api/artifact        - Generate PDF/PPT
GET  /api/download/{file} - Download artifact
```

### Agent System

The application uses a **Multi-Agent System** coordinated by an orchestrator following the Model Context Protocol (MCP) pattern.

#### 1. Agent Orchestrator

**Responsibilities:**
- Route queries to appropriate agents
- Manage agent confidence scoring
- Handle ambiguous queries
- Cache video processing results
- Coordinate multi-agent workflows

**Query Routing Algorithm:**
```python
1. Calculate confidence scores for each agent
2. Select agent with highest confidence
3. If confidence < threshold:
   - Request clarification from user
   - Consider multi-agent collaboration
4. Execute selected agent
5. Return results to user
```

#### 2. Transcription Agent

**Purpose:** Convert speech to text using Whisper

**Technology:**
- OpenAI Whisper (base model)
- OpenVINO optimization (optional)

**Process:**
1. Extract audio from video
2. Load Whisper model
3. Transcribe audio to text
4. Return transcription with timestamps

**Confidence Keywords:** transcribe, transcript, speech, audio, said

#### 3. Vision Agent

**Purpose:** Analyze visual content in video frames

**Technology:**
- OpenCV (frame extraction)
- Object detection (mock implementation - ready for YOLO)
- OCR for text detection (ready for Tesseract)

**Process:**
1. Extract key frames (1 per 30 frames)
2. Detect objects in frames
3. Perform OCR on text/graphs
4. Generate scene descriptions

**Confidence Keywords:** see, visual, object, graph, chart, display

#### 4. Generation Agent

**Purpose:** Create summaries, insights, and content

**Capabilities:**
- Summarization
- Key point extraction
- Insight generation
- Question generation

**Process:**
1. Receive transcription and visual data
2. Apply task-specific generation logic
3. Format output (markdown)
4. Return generated content

**Confidence Keywords:** summarize, create, generate, explain, insights

#### 5. Artifact Agent

**Purpose:** Generate PDF and PowerPoint documents

**Technology:**
- FPDF2 (PDF generation)
- python-pptx (PowerPoint generation)

**Process:**
1. Receive content from Generation Agent
2. Format content for document type
3. Add images/visuals
4. Generate and save artifact
5. Return download link

**Confidence Keywords:** pdf, powerpoint, presentation, report, export

### Storage Layer

**Database Schema:**

```sql
-- Sessions table
CREATE TABLE sessions (
    session_id TEXT PRIMARY KEY,
    user_id TEXT,
    video_id TEXT,
    video_filename TEXT,
    created_at INTEGER,
    last_accessed INTEGER
);

-- Videos table
CREATE TABLE videos (
    video_id TEXT PRIMARY KEY,
    filename TEXT,
    filepath TEXT,
    duration REAL,
    transcription TEXT,
    detected_objects TEXT,  -- JSON array
    key_frames TEXT,        -- JSON array
    processed_at INTEGER
);

-- Messages table
CREATE TABLE messages (
    message_id TEXT PRIMARY KEY,
    session_id TEXT,
    sender TEXT,           -- 'user' or 'agent'
    content TEXT,
    agent_type TEXT,
    timestamp INTEGER,
    FOREIGN KEY (session_id) REFERENCES sessions(session_id)
);

-- Artifacts table
CREATE TABLE artifacts (
    artifact_id TEXT PRIMARY KEY,
    session_id TEXT,
    artifact_type TEXT,    -- 'pdf' or 'ppt'
    filename TEXT,
    filepath TEXT,
    created_at INTEGER,
    FOREIGN KEY (session_id) REFERENCES sessions(session_id)
);
```

### AI Models

All models run locally - no cloud API calls.

**Whisper (Transcription):**
- Model: `base` (~140MB)
- Languages: 99 languages supported
- Accuracy: ~90% for clear audio
- Speed: ~0.5-1x real-time

**Vision Processing:**
- OpenCV for frame extraction
- Ready for YOLO/similar for object detection
- Ready for Tesseract for OCR

**Text Generation:**
- Currently rule-based
- Ready for local LLM (FLAN-T5, GPT-2, etc.)

## Data Flow

### Video Upload Flow

```
1. User uploads video file
   ↓
2. Frontend validates file
   ↓
3. Upload to backend (/api/upload)
   ↓
4. Backend saves file to storage
   ↓
5. Create session in database
   ↓
6. Orchestrator processes video:
   ├─ Transcription Agent → Extract audio → Transcribe
   └─ Vision Agent → Extract frames → Analyze
   ↓
7. Save results to database
   ↓
8. Return session_id to frontend
   ↓
9. Display initial analysis in chat
```

### Chat Interaction Flow

```
1. User sends message
   ↓
2. Frontend POST to /api/chat
   ↓
3. Save user message to database
   ↓
4. Orchestrator routes query:
   ├─ Calculate confidence scores
   ├─ Select best agent
   └─ Execute agent with video data
   ↓
5. Agent processes query
   ↓
6. Return response
   ↓
7. Save agent response to database
   ↓
8. Return to frontend
   ↓
9. Display in chat interface
```

### Artifact Generation Flow

```
1. User requests artifact (PDF/PPT)
   ↓
2. Frontend POST to /api/artifact
   ↓
3. Orchestrator:
   ├─ Get content from Generation Agent
   └─ Pass to Artifact Agent
   ↓
4. Artifact Agent:
   ├─ Format content
   ├─ Add images
   └─ Generate document
   ↓
5. Save artifact metadata
   ↓
6. Return download URL
   ↓
7. User downloads file
```

## Security Considerations

**Local-First Architecture:**
- No data sent to cloud
- All processing on local machine
- Files stored in local filesystem

**Input Validation:**
- File type checking
- File size limits (100MB)
- Video duration limits (5 min recommended)

**Database:**
- SQLite with no remote access
- Local file permissions

## Performance Optimization

**Caching:**
- Video processing results cached in memory
- Session data persisted to database
- Model weights loaded once

**Async Processing:**
- FastAPI async endpoints
- Background processing for video analysis
- Non-blocking chat responses

**Resource Management:**
- Model unloading for memory conservation
- Frame sampling to reduce processing
- Progressive loading in UI

## Extensibility

**Adding New Agents:**

```python
from agents.base_agent import BaseAgent

class CustomAgent(BaseAgent):
    def __init__(self):
        super().__init__("Custom")

    def process(self, input_data):
        # Implementation
        pass

    def can_handle(self, query):
        # Confidence scoring
        pass

# Register in orchestrator
orchestrator.agents.append(CustomAgent())
```

**Adding New Models:**
- Replace mock implementations with real models
- Update agent process() methods
- Maintain interface compatibility

## Future Enhancements

- [ ] Real-time streaming video support
- [ ] Multi-language UI
- [ ] Advanced object detection (YOLO)
- [ ] Local LLM integration (Llama, Mistral)
- [ ] Video editing capabilities
- [ ] Batch processing
- [ ] Custom agent plugins
- [ ] Desktop app packaging (Tauri/Electron)
