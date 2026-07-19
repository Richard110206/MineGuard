<script setup>
import { computed } from 'vue'
import { Bar } from 'vue-chartjs'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Tooltip,
} from 'chart.js'

ChartJS.register(CategoryScale, LinearScale, BarElement, Tooltip)

const props = defineProps({
  distribution: { type: Object, default: () => ({}) },
})

const chartData = computed(() => {
  const entries = Object.entries(props.distribution)
  return {
    labels: entries.map(([k]) => k),
    datasets: [{
      data: entries.map(([, v]) => v),
      backgroundColor: entries.map((_, i) => {
        const ratio = i / Math.max(entries.length - 1, 1)
        const r = Math.round(56 + ratio * (52 - 56))
        const g = Math.round(189 + ratio * (211 - 189))
        const b = Math.round(248 + ratio * (153 - 248))
        return `rgba(${r}, ${g}, ${b}, 0.35)`
      }),
      borderColor: entries.map((_, i) => {
        const ratio = i / Math.max(entries.length - 1, 1)
        const r = Math.round(56 + ratio * (52 - 56))
        const g = Math.round(189 + ratio * (211 - 189))
        const b = Math.round(248 + ratio * (153 - 248))
        return `rgba(${r}, ${g}, ${b}, 0.7)`
      }),
      borderWidth: 1,
      borderRadius: 2,
      barPercentage: 0.85,
    }],
  }
})

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: { display: false },
    tooltip: {
      backgroundColor: '#1a2230',
      titleColor: '#e2e8f0',
      bodyColor: '#67e8f9',
      borderColor: 'rgba(56, 189, 248, 0.2)',
      borderWidth: 1,
      titleFont: { family: 'JetBrains Mono', size: 10 },
      bodyFont: { family: 'JetBrains Mono', size: 11 },
      padding: 8,
      cornerRadius: 3,
    },
  },
  scales: {
    x: {
      grid: { display: false },
      ticks: {
        color: '#475569',
        font: { family: 'JetBrains Mono', size: 9 },
      },
    },
    y: {
      grid: { color: 'rgba(56, 189, 248, 0.04)', drawBorder: false },
      ticks: {
        color: '#475569',
        font: { family: 'JetBrains Mono', size: 9 },
      },
    },
  },
}
</script>

<template>
  <div class="chart-container">
    <div class="chart-label">CONFIDENCE DISTRIBUTION</div>
    <div class="chart-wrap">
      <Bar v-if="Object.keys(distribution).length" :data="chartData" :options="chartOptions" />
      <div v-else class="chart-empty">No data yet</div>
    </div>
  </div>
</template>

<style scoped>
.chart-container {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.chart-label {
  font-size: 8px;
  font-weight: 600;
  letter-spacing: 1.4px;
  color: var(--text-muted);
}

.chart-wrap {
  height: 100px;
  position: relative;
}

.chart-empty {
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--text-muted);
  font-size: 10px;
  opacity: 0.5;
}
</style>
