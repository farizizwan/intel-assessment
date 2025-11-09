"""
Local SQLite database for chat history and session management
"""
import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Optional
import os


class Database:
    def __init__(self, db_path: str = "storage/video_intelligence.db"):
        self.db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.init_database()

    def init_database(self):
        """Initialize database tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Sessions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                session_id TEXT PRIMARY KEY,
                user_id TEXT,
                video_id TEXT,
                video_filename TEXT,
                created_at INTEGER,
                last_accessed INTEGER
            )
        """)

        # Videos table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS videos (
                video_id TEXT PRIMARY KEY,
                filename TEXT,
                filepath TEXT,
                duration REAL,
                transcription TEXT,
                detected_objects TEXT,
                key_frames TEXT,
                processed_at INTEGER
            )
        """)

        # Messages table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                message_id TEXT PRIMARY KEY,
                session_id TEXT,
                sender TEXT,
                content TEXT,
                agent_type TEXT,
                timestamp INTEGER,
                FOREIGN KEY (session_id) REFERENCES sessions (session_id)
            )
        """)

        # Artifacts table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS artifacts (
                artifact_id TEXT PRIMARY KEY,
                session_id TEXT,
                artifact_type TEXT,
                filename TEXT,
                filepath TEXT,
                created_at INTEGER,
                FOREIGN KEY (session_id) REFERENCES sessions (session_id)
            )
        """)

        conn.commit()
        conn.close()

    def create_session(self, session_id: str, user_id: str = "default",
                      video_id: Optional[str] = None,
                      video_filename: Optional[str] = None) -> bool:
        """Create a new session"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            timestamp = int(datetime.now().timestamp())
            cursor.execute("""
                INSERT INTO sessions (session_id, user_id, video_id, video_filename, created_at, last_accessed)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (session_id, user_id, video_id, video_filename, timestamp, timestamp))

            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error creating session: {e}")
            return False

    def save_video_metadata(self, video_id: str, filename: str, filepath: str,
                           duration: float, transcription: str = "",
                           detected_objects: List[str] = None,
                           key_frames: List[str] = None):
        """Save video processing metadata"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        timestamp = int(datetime.now().timestamp())
        cursor.execute("""
            INSERT OR REPLACE INTO videos
            (video_id, filename, filepath, duration, transcription, detected_objects, key_frames, processed_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            video_id, filename, filepath, duration, transcription,
            json.dumps(detected_objects or []),
            json.dumps(key_frames or []),
            timestamp
        ))

        conn.commit()
        conn.close()

    def add_message(self, message_id: str, session_id: str, sender: str,
                   content: str, agent_type: str = ""):
        """Add a chat message to the session"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        timestamp = int(datetime.now().timestamp())
        cursor.execute("""
            INSERT INTO messages (message_id, session_id, sender, content, agent_type, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (message_id, session_id, sender, content, agent_type, timestamp))

        # Update session last_accessed
        cursor.execute("""
            UPDATE sessions SET last_accessed = ? WHERE session_id = ?
        """, (timestamp, session_id))

        conn.commit()
        conn.close()

    def get_chat_history(self, session_id: str) -> List[Dict]:
        """Get all messages for a session"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT message_id, sender, content, agent_type, timestamp
            FROM messages
            WHERE session_id = ?
            ORDER BY timestamp ASC
        """, (session_id,))

        messages = []
        for row in cursor.fetchall():
            messages.append({
                "id": row[0],
                "sender": row[1],
                "content": row[2],
                "agent_type": row[3],
                "timestamp": row[4]
            })

        conn.close()
        return messages

    def get_video_metadata(self, video_id: str) -> Optional[Dict]:
        """Get video metadata"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT video_id, filename, filepath, duration, transcription, detected_objects, key_frames
            FROM videos
            WHERE video_id = ?
        """, (video_id,))

        row = cursor.fetchone()
        conn.close()

        if row:
            return {
                "video_id": row[0],
                "filename": row[1],
                "filepath": row[2],
                "duration": row[3],
                "transcription": row[4],
                "detected_objects": json.loads(row[5]),
                "key_frames": json.loads(row[6])
            }
        return None

    def list_sessions(self, user_id: str = "default") -> List[Dict]:
        """List all sessions for a user"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT s.session_id, s.video_filename, s.created_at, s.last_accessed,
                   COUNT(m.message_id) as message_count
            FROM sessions s
            LEFT JOIN messages m ON s.session_id = m.session_id
            WHERE s.user_id = ?
            GROUP BY s.session_id
            ORDER BY s.last_accessed DESC
        """, (user_id,))

        sessions = []
        for row in cursor.fetchall():
            sessions.append({
                "session_id": row[0],
                "video_filename": row[1] or "No video",
                "created_at": row[2],
                "last_accessed": row[3],
                "message_count": row[4]
            })

        conn.close()
        return sessions

    def save_artifact(self, artifact_id: str, session_id: str,
                     artifact_type: str, filename: str, filepath: str):
        """Save artifact metadata"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        timestamp = int(datetime.now().timestamp())
        cursor.execute("""
            INSERT INTO artifacts (artifact_id, session_id, artifact_type, filename, filepath, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (artifact_id, session_id, artifact_type, filename, filepath, timestamp))

        conn.commit()
        conn.close()
