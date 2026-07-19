<script setup>
import { ref, onMounted } from 'vue'
import { useStreamStore } from '../../stores/stream'
import { useStatisticsStore } from '../../stores/statistics'
import api from '../../services/api'

const streamStore = useStreamStore()
const statsStore = useStatisticsStore()
const models = ref(['yolo11n', 'yolo11s', 'yolo11m', 'yolo11l', 'yolo11x'])
const toggling = ref(false)

onMounted(async () => {
  try {
    const res = await api.getModels()
    if (res.data.models?.length) {
      models.value = res.data.models
    }
  } catch (e) {
    // fallback to defaults
  }
})

async function handleToggle() {
  if (toggling.value) return
  toggling.value = true
  try {
    if (streamStore.isRunning) {
      await streamStore.stopStream()
      statsStore.resetStats()
    } else {
      await streamStore.startStream()
    }
  } finally {
    toggling.value = false
  }
}
</script>

<template>
  <div class="stream-controls">
    <div class="controls-header">
      <span class="controls-title">STREAM CONTROL</span>
      <span class="controls-line" />
    </div>

    <div class="control-group">
      <label class="label">Source</label>
      <input
        type="text"
        v-model="streamStore.source"
        placeholder="RTSP url or camera index (0)"
        :disabled="streamStore.isRunning"
      />
    </div>

    <div class="control-row">
      <div class="control-group flex-1">
        <label class="label">Model</label>
        <select v-model="streamStore.modelName" :disabled="streamStore.isRunning">
          <option v-for="m in models" :key="m" :value="m">{{ m.toUpperCase() }}</option>
        </select>
      </div>
      <div class="control-group flex-1">
        <label class="label">Target FPS</label>
        <select v-model.number="streamStore.fpsTarget" :disabled="streamStore.isRunning">
          <option :value="5">5</option>
          <option :value="10">10</option>
          <option :value="15">15</option>
          <option :value="24">24</option>
          <option :value="30">30</option>
        </select>
      </div>
    </div>

    <div class="control-group">
      <div class="slider-header">
        <label class="label">Confidence</label>
        <span class="slider-value">{{ (streamStore.confidence * 100).toFixed(0) }}%</span>
      </div>
      <input
        type="range"
        v-model.number="streamStore.confidence"
        min="0.01"
        max="1"
        step="0.01"
        :disabled="streamStore.isRunning"
      />
    </div>

    <button
      class="toggle-btn"
      :class="{ running: streamStore.isRunning, error: streamStore.error }"
      :disabled="toggling"
      @click="handleToggle"
    >
      <span class="btn-indicator" />
      <span class="btn-text">{{ streamStore.isRunning ? 'STOP STREAM' : 'START STREAM' }}</span>
    </button>

    <div class="error-msg" v-if="streamStore.error">
      {{ streamStore.error }}
    </div>
  </div>
</template>

<style scoped>
.stream-controls {
  padding: 14px;
  background: var(--bg-secondary);
  border: 1px solid var(--border-default);
  border-radius: var(--radius-md);
}

.controls-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 14px;
}

.controls-title {
  font-family: var(--font-display);
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 2px;
  color: var(--text-muted);
  white-space: nowrap;
}

.controls-line {
  flex: 1;
  height: 1px;
  background: var(--border-subtle);
}

.control-group {
  margin-bottom: 12px;
}

.control-row {
  display: flex;
  gap: 10px;
}

.flex-1 {
  flex: 1;
}

.slider-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.slider-value {
  font-size: 10px;
  font-weight: 600;
  color: var(--text-accent);
  font-variant-numeric: tabular-nums;
}

.toggle-btn {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 10px;
  font-family: var(--font-display);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 2px;
  border: 1px solid var(--cyan-dim);
  border-radius: var(--radius-sm);
  background: rgba(14, 116, 144, 0.1);
  color: var(--cyan);
  cursor: pointer;
  transition: all var(--transition-fast);
}

.toggle-btn:hover {
  background: rgba(14, 116, 144, 0.2);
  border-color: var(--cyan);
}

.toggle-btn.running {
  border-color: var(--red-dim);
  background: var(--red-glow);
  color: var(--red);
}

.toggle-btn.running:hover {
  border-color: var(--red);
  background: rgba(248, 113, 113, 0.2);
}

.toggle-btn.error {
  border-color: var(--amber-dim);
}

.btn-indicator {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--cyan);
}

.toggle-btn.running .btn-indicator {
  background: var(--red);
  animation: pulse-dot 1s ease-in-out infinite;
}

.btn-text {
  font-size: 10px;
}

.error-msg {
  margin-top: 8px;
  padding: 6px 10px;
  background: var(--red-glow);
  border: 1px solid rgba(248, 113, 113, 0.2);
  border-radius: var(--radius-sm);
  font-size: 10px;
  color: var(--red);
  animation: fade-in var(--transition-base);
}
</style>
