import { defineStore } from 'pinia'
import { ref } from 'vue'
import api from '../services/api'

export const useStreamStore = defineStore('stream', () => {
  const isRunning = ref(false)
  const source = ref('0')
  const modelName = ref('yolo11n')
  const confidence = ref(0.25)
  const fpsTarget = ref(15)
  const error = ref(null)
  const wsConnected = ref(false)

  function setWsConnected(value) {
    wsConnected.value = value
  }

  function clearError() {
    error.value = null
  }

  async function startStream() {
    try {
      error.value = null
      await api.startStream({
        source: source.value,
        model_name: modelName.value,
        confidence: confidence.value,
        fps_target: fpsTarget.value,
      })
      isRunning.value = true
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to start stream'
      throw err
    }
  }

  async function stopStream() {
    try {
      error.value = null
      await api.stopStream()
      isRunning.value = false
    } catch (err) {
      error.value = err.response?.data?.error || 'Failed to stop stream'
      throw err
    }
  }

  return {
    isRunning,
    source,
    modelName,
    confidence,
    fpsTarget,
    error,
    wsConnected,
    setWsConnected,
    clearError,
    startStream,
    stopStream,
  }
})
