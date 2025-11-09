/**
 * Tauri-specific API wrapper
 * Provides desktop app features like native file dialogs
 */

import { invoke } from '@tauri-apps/api/core'

/**
 * Check if running in Tauri (desktop app)
 */
export const isTauri = () => {
  return window.__TAURI__ !== undefined
}

/**
 * Open native file dialog for video selection
 */
export const openVideoDialog = async () => {
  if (!isTauri()) {
    throw new Error('File dialog only available in desktop app')
  }

  try {
    const filePath = await invoke('open_file_dialog')
    return filePath
  } catch (error) {
    console.error('Failed to open file dialog:', error)
    throw error
  }
}

/**
 * Greet command (example)
 */
export const greet = async (name) => {
  if (!isTauri()) {
    return `Hello, ${name}!`
  }

  try {
    return await invoke('greet', { name })
  } catch (error) {
    console.error('Greet command failed:', error)
    return `Hello, ${name}!`
  }
}

export default {
  isTauri,
  openVideoDialog,
  greet
}
