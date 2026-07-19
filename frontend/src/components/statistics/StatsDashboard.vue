<script setup>
import { computed } from 'vue'
import { useStatisticsStore } from '../../stores/statistics'
import ObjectCountChart from './ObjectCountChart.vue'
import ConfidenceChart from './ConfidenceChart.vue'
import ClassTable from './ClassTable.vue'

const statsStore = useStatisticsStore()

const summaryCards = computed(() => [
  { label: 'FRAMES', value: statsStore.totalFrames, color: 'cyan' },
  { label: 'OBJECTS', value: statsStore.totalObjects, color: 'blue' },
  { label: 'FPS', value: statsStore.fps, color: 'green' },
  { label: 'AVG/FRAME', value: statsStore.avgObjectsPerFrame, color: 'amber' },
])
</script>

<template>
  <div class="stats-dashboard">
    <div class="section-header">
      <span class="section-title">ANALYTICS</span>
      <span class="section-line" />
    </div>

    <!-- Summary cards -->
    <div class="summary-grid">
      <div v-for="card in summaryCards" :key="card.label" class="summary-card" :class="card.color">
        <span class="card-value">{{ card.value }}</span>
        <span class="card-label">{{ card.label }}</span>
      </div>
    </div>

    <!-- Charts -->
    <div class="chart-section">
      <ObjectCountChart :class-counts="statsStore.classCounts" />
    </div>

    <div class="chart-section">
      <ConfidenceChart :distribution="statsStore.confidenceDistribution" />
    </div>

    <!-- Table -->
    <ClassTable :class-counts="statsStore.classCounts" />
  </div>
</template>

<style scoped>
.stats-dashboard {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.section-header {
  display: flex;
  align-items: center;
  gap: 10px;
}

.section-title {
  font-family: var(--font-display);
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 2px;
  color: var(--text-muted);
  white-space: nowrap;
}

.section-line {
  flex: 1;
  height: 1px;
  background: var(--border-subtle);
}

.summary-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
}

.summary-card {
  background: var(--bg-tertiary);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-sm);
  padding: 10px 12px;
  display: flex;
  flex-direction: column;
  gap: 2px;
  transition: border-color var(--transition-fast);
}

.summary-card:hover {
  border-color: var(--border-default);
}

.summary-card.cyan .card-value { color: var(--cyan); }
.summary-card.blue .card-value { color: var(--blue); }
.summary-card.green .card-value { color: var(--green); }
.summary-card.amber .card-value { color: var(--amber); }

.card-value {
  font-size: 18px;
  font-weight: 600;
  font-variant-numeric: tabular-nums;
  line-height: 1;
}

.card-label {
  font-size: 8px;
  font-weight: 600;
  letter-spacing: 1.4px;
  color: var(--text-muted);
}

.chart-section {
  background: var(--bg-tertiary);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-sm);
  padding: 12px;
}
</style>
