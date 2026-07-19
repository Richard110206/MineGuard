import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '../services/api'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(null)
  const token = ref(localStorage.getItem('access_token') || null)

  const isAuthenticated = computed(() => !!token.value)

  async function login(username, password) {
    const res = await api.login({ username, password })
    token.value = res.data.access
    localStorage.setItem('access_token', res.data.access)
    if (res.data.refresh) {
      localStorage.setItem('refresh_token', res.data.refresh)
    }
    await fetchProfile()
  }

  async function register(username, password) {
    await api.register({ username, password, password_confirm: password })
  }

  function logout() {
    user.value = null
    token.value = null
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
  }

  async function fetchProfile() {
    try {
      const res = await api.getProfile()
      user.value = res.data
    } catch {
      logout()
    }
  }

  async function init() {
    if (token.value) {
      await fetchProfile()
    }
  }

  return {
    user,
    token,
    isAuthenticated,
    login,
    register,
    logout,
    fetchProfile,
    init,
  }
})
