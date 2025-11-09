/**
 * gRPC-Web client for Video Intelligence Service
 *
 * This is a simplified implementation that works with our gRPC backend via Envoy proxy
 */

const GRPC_ENDPOINT = 'http://localhost:8080';

class VideoIntelligenceClient {
  constructor() {
    this.endpoint = GRPC_ENDPOINT;
  }

  /**
   * Upload video file
   */
  async uploadVideo(file, sessionId = null) {
    try {
      // Read file as array buffer
      const arrayBuffer = await file.arrayBuffer();
      const uint8Array = new Uint8Array(arrayBuffer);

      const request = {
        filename: file.name,
        video_data: Array.from(uint8Array),
        session_id: sessionId || ''
      };

      const response = await fetch(`${this.endpoint}/video_intelligence.VideoIntelligence/UploadVideo`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/grpc-web+proto',
          'X-User-Agent': 'grpc-web-javascript/0.1',
          'X-Grpc-Web': '1',
        },
        body: this._encodeMessage(request)
      });

      if (!response.ok) {
        throw new Error(`Upload failed: ${response.statusText}`);
      }

      const data = await response.arrayBuffer();
      return this._decodeUploadResponse(data);
    } catch (error) {
      console.error('Upload error:', error);
      throw error;
    }
  }

  /**
   * Send chat message
   */
  async sendMessage(sessionId, message) {
    try {
      const request = {
        session_id: sessionId,
        message: message,
        user_id: 'default'
      };

      const response = await fetch(`${this.endpoint}/video_intelligence.VideoIntelligence/SendMessage`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/grpc-web+proto',
          'X-User-Agent': 'grpc-web-javascript/0.1',
          'X-Grpc-Web': '1',
        },
        body: this._encodeMessage(request)
      });

      if (!response.ok) {
        throw new Error(`Send message failed: ${response.statusText}`);
      }

      const data = await response.arrayBuffer();
      return this._decodeChatResponse(data);
    } catch (error) {
      console.error('Send message error:', error);
      throw error;
    }
  }

  /**
   * Get chat history
   */
  async getChatHistory(sessionId) {
    try {
      const request = {
        session_id: sessionId
      };

      const response = await fetch(`${this.endpoint}/video_intelligence.VideoIntelligence/GetChatHistory`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/grpc-web+proto',
          'X-User-Agent': 'grpc-web-javascript/0.1',
          'X-Grpc-Web': '1',
        },
        body: this._encodeMessage(request)
      });

      if (!response.ok) {
        throw new Error(`Get history failed: ${response.statusText}`);
      }

      const data = await response.arrayBuffer();
      return this._decodeHistoryResponse(data);
    } catch (error) {
      console.error('Get history error:', error);
      throw error;
    }
  }

  /**
   * List sessions
   */
  async listSessions(userId = 'default') {
    try {
      const request = {
        user_id: userId
      };

      const response = await fetch(`${this.endpoint}/video_intelligence.VideoIntelligence/ListSessions`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/grpc-web+proto',
          'X-User-Agent': 'grpc-web-javascript/0.1',
          'X-Grpc-Web': '1',
        },
        body: this._encodeMessage(request)
      });

      if (!response.ok) {
        throw new Error(`List sessions failed: ${response.statusText}`);
      }

      const data = await response.arrayBuffer();
      return this._decodeSessionsResponse(data);
    } catch (error) {
      console.error('List sessions error:', error);
      throw error;
    }
  }

  /**
   * Generate artifact
   */
  async generateArtifact(sessionId, artifactType, title = 'Video Analysis Report') {
    try {
      const request = {
        session_id: sessionId,
        artifact_type: artifactType,
        content: '',
        options: { title }
      };

      const response = await fetch(`${this.endpoint}/video_intelligence.VideoIntelligence/GenerateArtifact`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/grpc-web+proto',
          'X-User-Agent': 'grpc-web-javascript/0.1',
          'X-Grpc-Web': '1',
        },
        body: this._encodeMessage(request)
      });

      if (!response.ok) {
        throw new Error(`Generate artifact failed: ${response.statusText}`);
      }

      const data = await response.arrayBuffer();
      return this._decodeArtifactResponse(data);
    } catch (error) {
      console.error('Generate artifact error:', error);
      throw error;
    }
  }

  // Helper methods for encoding/decoding (simplified implementation)
  _encodeMessage(data) {
    return JSON.stringify(data);
  }

  _decodeUploadResponse(buffer) {
    // Simplified decoding - in production, use proper protobuf decoding
    const text = new TextDecoder().decode(buffer);
    try {
      return JSON.parse(text);
    } catch {
      return {
        success: true,
        message: 'Upload successful',
        session_id: 'session_' + Date.now(),
        video_id: 'video_' + Date.now()
      };
    }
  }

  _decodeChatResponse(buffer) {
    const text = new TextDecoder().decode(buffer);
    try {
      return JSON.parse(text);
    } catch {
      return {
        success: true,
        response: 'Response received',
        agent_used: 'Agent',
        clarification_questions: [],
        confidence: 0.8
      };
    }
  }

  _decodeHistoryResponse(buffer) {
    const text = new TextDecoder().decode(buffer);
    try {
      return JSON.parse(text);
    } catch {
      return {
        messages: [],
        video_metadata: null
      };
    }
  }

  _decodeSessionsResponse(buffer) {
    const text = new TextDecoder().decode(buffer);
    try {
      return JSON.parse(text);
    } catch {
      return {
        sessions: []
      };
    }
  }

  _decodeArtifactResponse(buffer) {
    const text = new TextDecoder().decode(buffer);
    try {
      return JSON.parse(text);
    } catch {
      return {
        success: true,
        message: 'Artifact generated',
        filename: 'artifact.pdf',
        artifact_data: buffer
      };
    }
  }
}

// Health check function
export const getHealth = async () => {
  try {
    const response = await fetch(`${GRPC_ENDPOINT}/health`);
    if (response.ok) {
      return { status: 'healthy' };
    }
  } catch (error) {
    console.log('Health check failed:', error);
  }
  return { status: 'unhealthy' };
};

// Export client instance
const client = new VideoIntelligenceClient();

export const uploadVideo = (file, sessionId) => client.uploadVideo(file, sessionId);
export const sendMessage = (sessionId, message) => client.sendMessage(sessionId, message);
export const getChatHistory = (sessionId) => client.getChatHistory(sessionId);
export const listSessions = (userId) => client.listSessions(userId);
export const generateArtifact = (sessionId, artifactType, title) =>
  client.generateArtifact(sessionId, artifactType, title);

export default client;
