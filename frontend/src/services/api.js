import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 10000,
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
  getModels() {
    return api.get('/models/')
  },
  startStream(data) {
    return api.post('/stream/start/', data)
  },
  stopStream() {
    return api.post('/stream/stop/')
  },
  getStatistics() {
    return api.get('/statistics/')
  },
  takeScreenshot() {
    return api.post('/screenshot/')
  },
  getScreenshots() {
    return api.get('/screenshots/')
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
