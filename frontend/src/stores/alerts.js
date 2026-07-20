import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '../services/api'

export const useAlertsStore = defineStore('alerts', () => {
  const alerts = ref([])
  const loading = ref(false)

  const alertCount = computed(() => alerts.value.length)

  function addAlerts(newAlerts) {
    for (const a of newAlerts) {
      alerts.value.unshift({
        id: Date.now() + Math.random(),
        timestamp: new Date().toISOString(),
        alert_type: a.type,
        severity: a.severity,
        message: a.message,
        class_name: a.class_name,
        person_count: a.person_count,
      })
    }
    // Keep max 50
    if (alerts.value.length > 50) {
      alerts.value = alerts.value.slice(0, 50)
    }
  }

  async function fetchAlerts(params) {
    loading.value = true
    try {
      const res = await api.getAlerts(params)
      alerts.value = res.data.map((a) => ({
        ...a,
        timestamp: a.timestamp,
      }))
    } catch (err) {
      console.error('Failed to fetch alerts:', err)
    } finally {
      loading.value = false
    }
  }

  async function resolveAlert(id) {
    try {
      await api.resolveAlert(id)
      alerts.value = alerts.value.filter((a) => a.id !== id)
    } catch (err) {
      console.error('Failed to resolve alert:', err)
    }
  }

  function clearAlerts() {
    alerts.value = []
  }

  return {
    alerts,
    loading,
    alertCount,
    addAlerts,
    fetchAlerts,
    resolveAlert,
    clearAlerts,
  }
})
