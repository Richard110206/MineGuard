import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useStatisticsStore = defineStore('statistics', () => {
  const totalFrames = ref(0)
  const totalObjects = ref(0)
  const elapsedSeconds = ref(0)
  const avgObjectsPerFrame = ref(0)
  const classCounts = ref({})
  const confidenceDistribution = ref({})
  const fps = ref(0)
  const personCount = ref(0)
  const safetyScore = ref(100)
  const violationCounts = ref({})
  const totalAlerts = ref(0)
  const maxPersonCount = ref(0)
  const personLimit = ref(10)

  const complianceRate = computed(() => {
    if (personCount.value === 0) return 100
    // Compliance rate based on safety score
    return safetyScore.value
  })

  function updateStats(stats) {
    if (!stats) return
    totalFrames.value = stats.total_frames || 0
    totalObjects.value = stats.total_objects || 0
    elapsedSeconds.value = stats.elapsed_seconds || 0
    avgObjectsPerFrame.value = stats.avg_objects_per_frame || 0
    classCounts.value = stats.class_counts || {}
    confidenceDistribution.value = stats.confidence_distribution || {}
    fps.value = stats.fps || 0
    // Safety fields from stats (sent every 10 frames)
    if (stats.person_count != null) personCount.value = stats.person_count
    if (stats.safety_score != null) safetyScore.value = stats.safety_score
    if (stats.violation_counts) violationCounts.value = stats.violation_counts
    if (stats.total_alerts != null) totalAlerts.value = stats.total_alerts
    if (stats.max_person_count != null) maxPersonCount.value = stats.max_person_count
    if (stats.person_limit != null) personLimit.value = stats.person_limit
  }

  function updateSafety(data) {
    if (data.personCount != null) personCount.value = data.personCount
    if (data.safetyScore != null) safetyScore.value = data.safetyScore
  }

  function resetStats() {
    totalFrames.value = 0
    totalObjects.value = 0
    elapsedSeconds.value = 0
    avgObjectsPerFrame.value = 0
    classCounts.value = {}
    confidenceDistribution.value = {}
    fps.value = 0
    personCount.value = 0
    safetyScore.value = 100
    violationCounts.value = {}
    totalAlerts.value = 0
    maxPersonCount.value = 0
  }

  return {
    totalFrames,
    totalObjects,
    elapsedSeconds,
    avgObjectsPerFrame,
    classCounts,
    confidenceDistribution,
    fps,
    personCount,
    safetyScore,
    violationCounts,
    totalAlerts,
    maxPersonCount,
    personLimit,
    complianceRate,
    updateStats,
    updateSafety,
    resetStats,
  }
})
