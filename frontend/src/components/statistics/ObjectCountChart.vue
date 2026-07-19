<script setup>
import { computed, watch, ref } from 'vue'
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
  classCounts: { type: Object, default: () => ({}) },
})

const chartData = computed(() => {
  const entries = Object.entries(props.classCounts).sort((a, b) => b[1] - a[1])
  return {
    labels: entries.map(([k]) => k),
    datasets: [{
      data: entries.map(([, v]) => v),
      backgroundColor: 'rgba(34, 211, 238, 0.25)',
      borderColor: 'rgba(34, 211, 238, 0.6)',
      borderWidth: 1,
      borderRadius: 2,
      barPercentage: 0.7,
    }],
  }
})

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  indexAxis: 'y',
  plugins: {
    legend: { display: false },
    tooltip: {
      backgroundColor: '#1a2230',
      titleColor: '#e2e8f0',
      bodyColor: '#22d3ee',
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
      grid: { color: 'rgba(56, 189, 248, 0.04)', drawBorder: false },
      ticks: {
        color: '#475569',
        font: { family: 'JetBrains Mono', size: 9 },
      },
    },
    y: {
      grid: { display: false },
      ticks: {
        color: '#94a3b8',
        font: { family: 'JetBrains Mono', size: 10 },
      },
    },
  },
}
</script>

<template>
  <div class="chart-container">
    <div class="chart-label">OBJECT COUNT</div>
    <div class="chart-wrap">
      <Bar v-if="Object.keys(classCounts).length" :data="chartData" :options="chartOptions" />
      <div v-else class="chart-empty">No detections yet</div>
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
  height: 140px;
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
