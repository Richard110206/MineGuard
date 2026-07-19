import { defineStore } from 'pinia'
import { ref } from 'vue'
import api from '../services/api'

export const useScreenshotsStore = defineStore('screenshots', () => {
  const screenshots = ref([])
  const loading = ref(false)

  async function takeScreenshot() {
    try {
      const res = await api.takeScreenshot()
      screenshots.value.unshift(res.data)
      if (screenshots.value.length > 50) {
        screenshots.value = screenshots.value.slice(0, 50)
      }
      return res.data
    } catch (err) {
      console.error('Screenshot failed:', err)
      throw err
    }
  }

  async function fetchScreenshots() {
    loading.value = true
    try {
      const res = await api.getScreenshots()
      screenshots.value = res.data
    } catch (err) {
      console.error('Fetch screenshots failed:', err)
    } finally {
      loading.value = false
    }
  }

  return { screenshots, loading, takeScreenshot, fetchScreenshots }
})
