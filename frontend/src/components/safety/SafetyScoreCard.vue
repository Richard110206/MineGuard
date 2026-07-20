<script setup>
import { computed } from 'vue'
import { useStatisticsStore } from '../../stores/statistics'

const statsStore = useStatisticsStore()

const scoreColor = computed(() => {
  const s = statsStore.safetyScore
  if (s >= 80) return 'var(--green)'
  if (s >= 50) return 'var(--amber)'
  return 'var(--red)'
})

const scoreLabel = computed(() => {
  const s = statsStore.safetyScore
  if (s >= 80) return 'SAFE'
  if (s >= 50) return 'CAUTION'
  return 'DANGER'
})

const scoreBg = computed(() => {
  const s = statsStore.safetyScore
  if (s >= 80) return 'var(--green-glow)'
  if (s >= 50) return 'var(--amber-glow)'
  return 'var(--red-glow)'
})
</script>

<template>
  <div class="safety-card">
    <div class="card-header">
      <span class="card-title">SAFETY STATUS</span>
    </div>
    <div class="card-body">
      <div class="score-ring" :style="{ borderColor: scoreColor, boxShadow: `0 0 20px ${scoreBg}` }">
        <div class="score-number" :style="{ color: scoreColor }">{{ statsStore.safetyScore }}</div>
        <div class="score-label" :style="{ color: scoreColor }">{{ scoreLabel }}</div>
      </div>
      <div class="metrics">
        <div class="metric">
          <span class="metric-value">{{ statsStore.personCount }}</span>
          <span class="metric-dim">WORKERS</span>
        </div>
        <div class="metric-sep" />
        <div class="metric">
          <span class="metric-value">{{ statsStore.totalAlerts }}</span>
          <span class="metric-dim">ALERTS</span>
        </div>
        <div class="metric-sep" />
        <div class="metric">
          <span class="metric-value">{{ statsStore.maxPersonCount }}</span>
          <span class="metric-dim">PEAK</span>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.safety-card {
  background: var(--bg-secondary);
  border: 1px solid var(--border-default);
  border-radius: var(--radius-md);
  padding: 14px;
}

.card-header {
  margin-bottom: 12px;
}

.card-title {
  font-family: var(--font-display);
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 2px;
  color: var(--text-muted);
}

.card-body {
  display: flex;
  gap: 14px;
  align-items: center;
}

.score-ring {
  width: 72px;
  height: 72px;
  border-radius: 50%;
  border: 2px solid;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  transition: all 0.5s ease;
}

.score-number {
  font-family: var(--font-mono);
  font-size: 22px;
  font-weight: 700;
  line-height: 1;
  transition: color 0.5s ease;
}

.score-label {
  font-family: var(--font-display);
  font-size: 7px;
  font-weight: 700;
  letter-spacing: 1.5px;
  margin-top: 2px;
  transition: color 0.5s ease;
}

.metrics {
  flex: 1;
  display: flex;
  align-items: center;
  gap: 0;
}

.metric {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 3px;
}

.metric-value {
  font-family: var(--font-mono);
  font-size: 16px;
  font-weight: 700;
  color: var(--text-primary);
  font-variant-numeric: tabular-nums;
}

.metric-dim {
  font-size: 8px;
  font-weight: 600;
  letter-spacing: 1px;
  color: var(--text-muted);
}

.metric-sep {
  width: 1px;
  height: 28px;
  background: var(--border-subtle);
}
</style>
