import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 30000,
  headers: { 'Content-Type': 'application/json' },
})

// Request interceptor — attach JWT token
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// Response interceptor — handle 401
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      const currentPath = window.location.pathname
      if (currentPath !== '/login') {
        localStorage.removeItem('access_token')
        localStorage.removeItem('refresh_token')
        window.location.href = '/login'
      }
    }
    return Promise.reject(error)
  }
)

export default {
  // Models
  getModels() {
    return api.get('/models/')
  },
  // Stream
  startStream(data) {
    return api.post('/stream/start/', data)
  },
  stopStream() {
    return api.post('/stream/stop/')
  },
  // Statistics & Safety
  getStatistics() {
    return api.get('/statistics/')
  },
  getPersonLimit() {
    return api.get('/person-limit/')
  },
  setPersonLimit(limit) {
    return api.put('/person-limit/', { person_limit: limit })
  },
  // Screenshots
  takeScreenshot() {
    return api.post('/screenshot/')
  },
  getScreenshots() {
    return api.get('/screenshots/')
  },
  // Image Detection & Analysis
  detectImage(formData) {
    return api.post('/detect/image/', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    })
  },
  analyzeImage(formData) {
    return api.post('/analyze/image/', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
      timeout: 60000,
    })
  },
  // Alerts
  getAlerts(params) {
    return api.get('/alerts/', { params })
  },
  resolveAlert(id) {
    return api.patch(`/alerts/${id}/resolve/`)
  },
  // Auth
  login(data) {
    return api.post('/auth/token/', data)
  },
  register(data) {
    return api.post('/auth/register/', data)
  },
  getProfile() {
    return api.get('/auth/profile/')
  },
}
