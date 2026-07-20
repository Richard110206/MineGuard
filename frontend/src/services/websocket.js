export class StreamWebSocket {
  constructor(url) {
    this.url = url
    this.ws = null
    this.callbacks = {
      onFrame: [],
      onDetections: [],
      onAlerts: [],
      onStats: [],
      onOpen: [],
      onClose: [],
    }
    this.reconnectAttempts = 0
    this.maxReconnectAttempts = 10
    this.reconnectTimer = null
    this.shouldReconnect = false
  }

  connect() {
    this.shouldReconnect = true
    this._createConnection()
  }

  _createConnection() {
    this.ws = new WebSocket(this.url)

    this.ws.onopen = () => {
      this.reconnectAttempts = 0
      this.callbacks.onOpen.forEach((cb) => cb())
    }

    this.ws.onmessage = (event) => {
      try {
        const msg = JSON.parse(event.data)
        if (msg.type === 'frame') {
          this.callbacks.onFrame.forEach((cb) => cb(msg))
          if (msg.detections) {
            this.callbacks.onDetections.forEach((cb) => cb(msg.detections))
          }
          if (msg.alerts) {
            this.callbacks.onAlerts.forEach((cb) => cb(msg.alerts))
          }
        }
        if (msg.stats) {
          this.callbacks.onStats.forEach((cb) => cb(msg.stats))
        }
      } catch (e) {
        console.error('WebSocket message parse error:', e)
      }
    }

    this.ws.onclose = () => {
      this.callbacks.onClose.forEach((cb) => cb())
      if (this.shouldReconnect && this.reconnectAttempts < this.maxReconnectAttempts) {
        const delay = Math.min(1000 * 2 ** this.reconnectAttempts, 30000)
        this.reconnectAttempts++
        this.reconnectTimer = setTimeout(() => this._createConnection(), delay)
      }
    }

    this.ws.onerror = (error) => {
      console.error('WebSocket error:', error)
    }
  }

  disconnect() {
    this.shouldReconnect = false
    if (this.reconnectTimer) {
      clearTimeout(this.reconnectTimer)
    }
    if (this.ws) {
      this.ws.close()
      this.ws = null
    }
  }

  on(event, callback) {
    if (this.callbacks[event]) {
      this.callbacks[event].push(callback)
    }
  }

  off(event, callback) {
    if (this.callbacks[event]) {
      this.callbacks[event] = this.callbacks[event].filter((cb) => cb !== callback)
    }
  }
}
