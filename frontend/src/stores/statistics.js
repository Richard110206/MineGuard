import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useStatisticsStore = defineStore('statistics', () => {
  const totalFrames = ref(0)
  const totalObjects = ref(0)
  const elapsedSeconds = ref(0)
  const avgObjectsPerFrame = ref(0)
  const classCounts = ref({})
  const confidenceDistribution = ref({})
  const fps = ref(0)

  function updateStats(stats) {
    if (!stats) return
    totalFrames.value = stats.total_frames || 0
    totalObjects.value = stats.total_objects || 0
    elapsedSeconds.value = stats.elapsed_seconds || 0
    avgObjectsPerFrame.value = stats.avg_objects_per_frame || 0
    classCounts.value = stats.class_counts || {}
    confidenceDistribution.value = stats.confidence_distribution || {}
    fps.value = stats.fps || 0
  }

  function resetStats() {
    totalFrames.value = 0
    totalObjects.value = 0
    elapsedSeconds.value = 0
    avgObjectsPerFrame.value = 0
    classCounts.value = {}
    confidenceDistribution.value = {}
    fps.value = 0
  }

  return {
    totalFrames,
    totalObjects,
    elapsedSeconds,
    avgObjectsPerFrame,
    classCounts,
    confidenceDistribution,
    fps,
    updateStats,
    resetStats,
  }
})
