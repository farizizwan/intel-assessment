import React, { useState, useEffect, useRef } from 'react'
import ReactMarkdown from 'react-markdown'
import { FileText, FileSpreadsheet, Send, User, Bot } from 'lucide-react'
import { sendMessage, getChatHistory, generateArtifact, downloadArtifact } from '../services/api'

function ChatInterface({ sessionId }) {
  const [messages, setMessages] = useState([])
  const [inputValue, setInputValue] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [showArtifactMenu, setShowArtifactMenu] = useState(false)
  const messagesEndRef = useRef(null)

  useEffect(() => {
    loadChatHistory()
  }, [sessionId])

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const loadChatHistory = async () => {
    try {
      const response = await getChatHistory(sessionId)
      if (response.success) {
        setMessages(response.messages)
      }
    } catch (error) {
      console.error('Failed to load chat history:', error)
    }
  }

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  const handleSendMessage = async (e) => {
    e.preventDefault()

    if (!inputValue.trim() || isLoading) return

    const userMessage = inputValue.trim()
    setInputValue('')

    // Add user message to UI
    const newUserMessage = {
      id: Date.now().toString(),
      sender: 'user',
      content: userMessage,
      timestamp: Date.now(),
    }
    setMessages(prev => [...prev, newUserMessage])

    setIsLoading(true)

    try {
      const response = await sendMessage(sessionId, userMessage)

      if (response.success) {
        const agentMessage = {
          id: (Date.now() + 1).toString(),
          sender: 'agent',
          content: response.response,
          agent_type: response.agent_used,
          timestamp: Date.now(),
          confidence: response.confidence,
          clarifications: response.clarification_questions,
        }
        setMessages(prev => [...prev, agentMessage])
      } else {
        const errorMessage = {
          id: (Date.now() + 1).toString(),
          sender: 'agent',
          content: `Error: ${response.response}`,
          agent_type: 'System',
          timestamp: Date.now(),
        }
        setMessages(prev => [...prev, errorMessage])
      }
    } catch (error) {
      console.error('Failed to send message:', error)
      const errorMessage = {
        id: (Date.now() + 1).toString(),
        sender: 'agent',
        content: 'Failed to send message. Please try again.',
        agent_type: 'System',
        timestamp: Date.now(),
      }
      setMessages(prev => [...prev, errorMessage])
    } finally {
      setIsLoading(false)
    }
  }

  const handleGenerateArtifact = async (type) => {
    setShowArtifactMenu(false)
    setIsLoading(true)

    try {
      const response = await generateArtifact(sessionId, type)

      if (response.success) {
        const artifactMessage = {
          id: Date.now().toString(),
          sender: 'agent',
          content: `✓ ${type.toUpperCase()} generated successfully!\n\n**File:** ${response.filename}\n\n[Download](${response.download_url})`,
          agent_type: 'Artifact',
          timestamp: Date.now(),
        }
        setMessages(prev => [...prev, artifactMessage])
      }
    } catch (error) {
      console.error('Failed to generate artifact:', error)
    } finally {
      setIsLoading(false)
    }
  }

  const suggestedQuestions = [
    "Summarize this video",
    "What are the key points?",
    "What objects are visible?",
    "Generate a report",
  ]

  const handleSuggestionClick = (question) => {
    setInputValue(question)
  }

  return (
    <div className="chat-interface">
      <div className="chat-header">
        <h2>Video Analysis Chat</h2>
        <div className="chat-actions">
          <button
            className="btn-artifact"
            onClick={() => setShowArtifactMenu(!showArtifactMenu)}
          >
            📄 Generate Document
          </button>
          {showArtifactMenu && (
            <div className="artifact-menu">
              <button onClick={() => handleGenerateArtifact('pdf')}>
                📄 PDF Report
              </button>
              <button onClick={() => handleGenerateArtifact('ppt')}>
                📊 PowerPoint
              </button>
            </div>
          )}
        </div>
      </div>

      <div className="messages-container">
        {messages.length === 0 && (
          <div className="empty-state">
            <p>Start asking questions about your video!</p>
            <div className="suggestions">
              {suggestedQuestions.map((q, i) => (
                <button
                  key={i}
                  className="suggestion-chip"
                  onClick={() => handleSuggestionClick(q)}
                >
                  {q}
                </button>
              ))}
            </div>
          </div>
        )}

        {messages.map((message) => (
          <div
            key={message.id}
            className={`message ${message.sender === 'user' ? 'user-message' : 'agent-message'}`}
          >
            <div className="message-header">
              <span className="message-sender">
                {message.sender === 'user' ? '👤 You' : '🤖 ' + (message.agent_type || 'AI')}
              </span>
              {message.confidence && (
                <span className="confidence-badge">
                  {(message.confidence * 100).toFixed(0)}% confident
                </span>
              )}
            </div>
            <div className="message-content">
              <ReactMarkdown>{message.content}</ReactMarkdown>
            </div>
            {message.clarifications && message.clarifications.length > 0 && (
              <div className="clarifications">
                <p className="clarification-title">Need clarification:</p>
                {message.clarifications.map((q, i) => (
                  <p key={i} className="clarification-question">• {q}</p>
                ))}
              </div>
            )}
          </div>
        ))}

        {isLoading && (
          <div className="message agent-message loading">
            <div className="message-header">
              <span className="message-sender">🤖 AI</span>
            </div>
            <div className="message-content">
              <div className="typing-indicator">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      <form className="chat-input-form" onSubmit={handleSendMessage}>
        <input
          type="text"
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          placeholder="Ask a question about your video..."
          className="chat-input"
          disabled={isLoading}
        />
        <button
          type="submit"
          className="send-button"
          disabled={!inputValue.trim() || isLoading}
        >
          <svg
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
            width="24"
            height="24"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8"
            />
          </svg>
        </button>
      </form>
    </div>
  )
}

export default ChatInterface
