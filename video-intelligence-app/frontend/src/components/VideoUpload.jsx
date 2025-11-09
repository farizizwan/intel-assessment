import React, { useState, useCallback } from 'react'
import { useDropzone } from 'react-dropzone'
import { Upload, Mic, Eye, BarChart3, FileText, AlertCircle } from 'lucide-react'
import { uploadVideo } from '../services/api'
import { isTauri, openVideoDialog } from '../services/tauri-api'

function VideoUpload({ onVideoUploaded }) {
  const [uploading, setUploading] = useState(false)
  const [progress, setProgress] = useState(0)
  const [error, setError] = useState(null)

  const onDrop = useCallback(async (acceptedFiles) => {
    const file = acceptedFiles[0]

    if (!file) {
      setError('No file selected')
      return
    }

    if (!file.type.startsWith('video/')) {
      setError('Please upload a valid video file')
      return
    }

    const maxSize = 100 * 1024 * 1024
    if (file.size > maxSize) {
      setError('File size exceeds 100MB limit')
      return
    }

    try {
      setUploading(true)
      setError(null)
      setProgress(0)

      const progressInterval = setInterval(() => {
        setProgress(prev => {
          if (prev >= 90) {
            clearInterval(progressInterval)
            return 90
          }
          return prev + 10
        })
      }, 200)

      const response = await uploadVideo(file)

      clearInterval(progressInterval)
      setProgress(100)

      if (response.success) {
        setTimeout(() => {
          onVideoUploaded(response.session_id)
        }, 500)
      } else {
        setError('Upload failed: ' + response.message)
      }
    } catch (err) {
      console.error('Upload error:', err)
      setError('Failed to upload video. Please try again.')
    } finally {
      setUploading(false)
    }
  }, [onVideoUploaded])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'video/*': ['.mp4', '.mov', '.avi', '.mkv']
    },
    maxFiles: 1,
    disabled: uploading
  })

  return (
    <div className="video-upload">
      <div className="upload-header">
        <h2>Upload Video</h2>
        <p>Analyze video content with local AI agents</p>
      </div>

      <div
        {...getRootProps()}
        className={`dropzone ${isDragActive ? 'active' : ''} ${uploading ? 'uploading' : ''}`}
      >
        <input {...getInputProps()} />

        {uploading ? (
          <div className="upload-progress">
            <div className="spinner"></div>
            <p>Processing video...</p>
            <div className="progress-bar">
              <div
                className="progress-fill"
                style={{ width: `${progress}%` }}
              ></div>
            </div>
            <p className="progress-text">{progress}%</p>
          </div>
        ) : (
          <div className="upload-prompt">
            <Upload className="upload-icon" strokeWidth={1.5} />
            <p className="upload-main-text">
              {isDragActive
                ? 'Drop your video here'
                : 'Drag & drop video file'}
            </p>
            <p className="upload-sub-text">or click to browse</p>
            <p className="upload-info">
              MP4, MOV, AVI, MKV • Max 100MB • Under 5 minutes
            </p>
          </div>
        )}
      </div>

      {error && (
        <div className="error-message">
          <AlertCircle size={16} />
          <span>{error}</span>
        </div>
      )}

      <div className="features-grid">
        <div className="feature-card">
          <Mic className="feature-icon" strokeWidth={1.5} />
          <h3>Transcription</h3>
          <p>Automatic speech-to-text using Whisper AI</p>
        </div>
        <div className="feature-card">
          <Eye className="feature-icon" strokeWidth={1.5} />
          <h3>Vision Analysis</h3>
          <p>Detect objects and visual elements</p>
        </div>
        <div className="feature-card">
          <BarChart3 className="feature-icon" strokeWidth={1.5} />
          <h3>Insights</h3>
          <p>Generate summaries and key points</p>
        </div>
        <div className="feature-card">
          <FileText className="feature-icon" strokeWidth={1.5} />
          <h3>Export</h3>
          <p>Create PDF and PowerPoint reports</p>
        </div>
      </div>
    </div>
  )
}

export default VideoUpload
