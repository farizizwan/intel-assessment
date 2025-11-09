import React, { useState, useEffect } from 'react'
import { Brain, Circle, List, Plus } from 'lucide-react'
import VideoUpload from './components/VideoUpload'
import ChatInterface from './components/ChatInterface'
import SessionList from './components/SessionList'
import { getHealth, listSessions } from './services/api'
import './styles/App.css'

function App() {
  const [sessionId, setSessionId] = useState(null)
  const [videoUploaded, setVideoUploaded] = useState(false)
  const [sessions, setSessions] = useState([])
  const [isHealthy, setIsHealthy] = useState(false)
  const [showSessions, setShowSessions] = useState(false)

  useEffect(() => {
    // Check backend health
    checkHealth()
    loadSessions()
  }, [])

  const checkHealth = async () => {
    try {
      const response = await getHealth()
      setIsHealthy(response.status === 'healthy')
    } catch (error) {
      console.error('Backend not available:', error)
      setIsHealthy(false)
    }
  }

  const loadSessions = async () => {
    try {
      const response = await listSessions()
      if (response.success) {
        setSessions(response.sessions)
      }
    } catch (error) {
      console.error('Failed to load sessions:', error)
    }
  }

  const handleVideoUploaded = (session_id) => {
    setSessionId(session_id)
    setVideoUploaded(true)
    loadSessions() // Refresh session list
  }

  const handleSessionSelect = (session_id) => {
    setSessionId(session_id)
    setVideoUploaded(true)
    setShowSessions(false)
  }

  const handleNewSession = () => {
    setSessionId(null)
    setVideoUploaded(false)
  }

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-content">
          <h1>
            <Brain size={24} style={{ display: 'inline-block', marginRight: '8px', verticalAlign: 'middle' }} />
            Video Intelligence
          </h1>
          <div className="header-actions">
            <div className={`status-indicator ${isHealthy ? 'healthy' : 'unhealthy'}`}>
              <Circle size={8} fill="currentColor" />
              {isHealthy ? 'Online' : 'Offline'}
            </div>
            <button
              className="btn-secondary"
              onClick={() => setShowSessions(!showSessions)}
            >
              <List size={16} />
              {showSessions ? 'Hide Sessions' : 'Sessions'}
            </button>
            {videoUploaded && (
              <button
                className="btn-secondary"
                onClick={handleNewSession}
              >
                <Plus size={16} />
                New
              </button>
            )}
          </div>
        </div>
      </header>

      <main className="app-main">
        {showSessions && (
          <div className="sessions-sidebar">
            <SessionList
              sessions={sessions}
              currentSession={sessionId}
              onSessionSelect={handleSessionSelect}
            />
          </div>
        )}

        <div className="main-content">
          {!videoUploaded ? (
            <div className="upload-container">
              <VideoUpload onVideoUploaded={handleVideoUploaded} />
            </div>
          ) : (
            <ChatInterface sessionId={sessionId} />
          )}
        </div>
      </main>

      <footer className="app-footer">
        <p>Local AI Video Intelligence • All processing happens offline</p>
      </footer>
    </div>
  )
}

export default App
