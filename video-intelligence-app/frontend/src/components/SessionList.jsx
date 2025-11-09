import React from 'react'

function SessionList({ sessions, currentSession, onSessionSelect }) {
  const formatDate = (timestamp) => {
    const date = new Date(timestamp * 1000)
    return date.toLocaleDateString() + ' ' + date.toLocaleTimeString()
  }

  return (
    <div className="session-list">
      <h3>Previous Sessions</h3>
      {sessions.length === 0 ? (
        <p className="no-sessions">No previous sessions</p>
      ) : (
        <div className="sessions">
          {sessions.map((session) => (
            <div
              key={session.session_id}
              className={`session-item ${
                session.session_id === currentSession ? 'active' : ''
              }`}
              onClick={() => onSessionSelect(session.session_id)}
            >
              <div className="session-name">
                📹 {session.video_filename}
              </div>
              <div className="session-meta">
                <span className="session-messages">
                  {session.message_count} messages
                </span>
                <span className="session-date">
                  {formatDate(session.last_accessed)}
                </span>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

export default SessionList
