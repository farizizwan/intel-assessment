/**
 * API Service - Works with both REST and gRPC
 * Currently using REST for simplicity (no Envoy needed)
 */

import axios from 'axios'

const API_BASE_URL = 'http://localhost:8000/api'

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Health check
export const getHealth = async () => {
  const response = await axios.get('http://localhost:8000/health')
  return response.data
}

// Upload video
export const uploadVideo = async (file, sessionId = null) => {
  const formData = new FormData()
  formData.append('file', file)
  if (sessionId) {
    formData.append('session_id', sessionId)
  }

  const response = await api.post('/upload', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  })

  return response.data
}

// Send chat message
export const sendMessage = async (sessionId, message) => {
  const response = await api.post('/chat', {
    session_id: sessionId,
    message: message,
    user_id: 'default',
  })

  return response.data
}

// Get chat history
export const getChatHistory = async (sessionId) => {
  const response = await api.get(`/history/${sessionId}`)
  return response.data
}

// List sessions
export const listSessions = async (userId = 'default') => {
  const response = await api.get(`/sessions?user_id=${userId}`)
  return response.data
}

// Generate artifact
export const generateArtifact = async (sessionId, artifactType, title = 'Video Analysis Report') => {
  const response = await api.post('/artifact', {
    session_id: sessionId,
    artifact_type: artifactType,
    title: title,
  })

  return response.data
}

// Download artifact
export const downloadArtifact = (filename) => {
  return `${API_BASE_URL}/download/${filename}`
}

export default api
