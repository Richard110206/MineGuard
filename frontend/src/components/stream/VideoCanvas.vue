<script setup>
import { ref, computed, onUnmounted, watch } from 'vue'
import { useStreamStore } from '../../stores/stream'
import { useStatisticsStore } from '../../stores/statistics'
import { useAlertsStore } from '../../stores/alerts'
import { StreamWebSocket } from '../../services/websocket'
import { useCanvas } from '../../composables/useCanvas'

const streamStore = useStreamStore()
const statsStore = useStatisticsStore()
const alertsStore = useAlertsStore()
const { canvasRef, drawFrame } = useCanvas()

const scoreClass = computed(() => {
  const s = statsStore.safetyScore
  if (s >= 80) return 'green'
  if (s >= 50) return 'yellow'
  return 'red'
})

let ws = null
let currentDetections = []
let currentSafetyScore = 100

function connectWS() {
  if (ws) ws.disconnect()

  const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:'
  ws = new StreamWebSocket(`${protocol}//${window.location.host}/ws/stream/`)

  ws.on('onFrame', (msg) => {
    drawFrame(msg.data, currentDetections, currentSafetyScore)
  })

  ws.on('onDetections', (detections) => {
    currentDetections = detections
  })

  ws.on('onAlerts', (alerts) => {
    alertsStore.addAlerts(alerts)
  })

  ws.on('onStats', (stats) => {
    statsStore.updateStats(stats)
    if (stats.safety_score != null) {
      currentSafetyScore = stats.safety_score
    }
  })

  ws.on('onOpen', () => {
    streamStore.setWsConnected(true)
  })

  ws.on('onClose', () => {
    streamStore.setWsConnected(false)
    ws = null
  })

  ws.connect()
}

watch(() => streamStore.isRunning, (running) => {
  if (running && !ws) {
    currentDetections = []
    currentSafetyScore = 100
    connectWS()
  } else if (!running && ws) {
    ws.disconnect()
    ws = null
  }
})

onUnmounted(() => {
  if (ws) ws.disconnect()
  ws = null
})
</script>

<template>
  <div class="video-canvas-wrapper">
    <div class="canvas-frame" :class="{ active: streamStore.isRunning }">
      <!-- Corner brackets -->
      <div class="corner tl" />
      <div class="corner tr" />
      <div class="corner bl" />
      <div class="corner br" />

      <canvas ref="canvasRef" class="video-canvas" />

      <!-- Overlay when inactive -->
      <div class="canvas-overlay" v-if="!streamStore.isRunning">
        <div class="overlay-icon">
          <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1">
            <polygon points="23 7 16 12 23 17 23 7" />
            <rect x="1" y="5" width="15" height="14" rx="2" ry="2" />
          </svg>
        </div>
        <div class="overlay-text">NO SIGNAL</div>
        <div class="overlay-sub">Configure source and start stream</div>
      </div>
    </div>

    <!-- Info bar -->
    <div class="canvas-info-bar" v-if="streamStore.isRunning">
      <div class="info-left">
        <span class="rec-dot" />
        <span class="info-label">LIVE</span>
      </div>
      <div class="info-center">
        <span class="info-dim">YOLOV11</span>
        <span class="info-sep">·</span>
        <span class="info-value">{{ statsStore.fps }} FPS</span>
        <span class="info-sep">·</span>
        <span class="info-value person-count">{{ statsStore.personCount }} workers</span>
      </div>
      <div class="info-right">
        <span class="score-badge" :class="scoreClass">{{ statsStore.safetyScore }}</span>
        <span class="info-dim">{{ statsStore.elapsedSeconds }}s</span>
      </div>
    </div>
  </div>
</template>

<style scoped>
.video-canvas-wrapper {
  flex: 1;
  display: flex;
  flex-direction: column;
  min-height: 0;
}

.canvas-frame {
  flex: 1;
  position: relative;
  background: var(--bg-void);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 0;
  transition: border-color var(--transition-slow);
}

.canvas-frame.active {
  border-color: var(--border-active);
}

.corner {
  position: absolute;
  width: 20px;
  height: 20px;
  z-index: 2;
  pointer-events: none;
}

.corner::before, .corner::after {
  content: '';
  position: absolute;
  background: var(--cyan-dim);
  opacity: 0.5;
}

.corner.tl { top: 8px; left: 8px; }
.corner.tl::before { width: 20px; height: 1px; top: 0; left: 0; }
.corner.tl::after { width: 1px; height: 20px; top: 0; left: 0; }

.corner.tr { top: 8px; right: 8px; }
.corner.tr::before { width: 20px; height: 1px; top: 0; right: 0; }
.corner.tr::after { width: 1px; height: 20px; top: 0; right: 0; }

.corner.bl { bottom: 8px; left: 8px; }
.corner.bl::before { width: 20px; height: 1px; bottom: 0; left: 0; }
.corner.bl::after { width: 1px; height: 20px; bottom: 0; left: 0; }

.corner.br { bottom: 8px; right: 8px; }
.corner.br::before { width: 20px; height: 1px; bottom: 0; right: 0; }
.corner.br::after { width: 1px; height: 20px; bottom: 0; right: 0; }

.canvas-frame.active .corner::before,
.canvas-frame.active .corner::after {
  background: var(--cyan);
  opacity: 0.7;
}

.video-canvas {
  max-width: 100%;
  max-height: 100%;
  display: block;
  image-rendering: auto;
}

.canvas-overlay {
  position: absolute;
  inset: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 12px;
  z-index: 3;
  background: rgba(4, 6, 11, 0.85);
}

.overlay-icon {
  color: var(--text-muted);
  opacity: 0.4;
}

.overlay-text {
  font-family: var(--font-display);
  font-size: 18px;
  font-weight: 700;
  letter-spacing: 6px;
  color: var(--text-muted);
}

.overlay-sub {
  font-size: 10px;
  color: var(--text-muted);
  opacity: 0.5;
  letter-spacing: 0.5px;
}

.canvas-info-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 6px 14px;
  background: var(--bg-secondary);
  border-top: 1px solid var(--border-subtle);
  border-radius: 0 0 var(--radius-md) var(--radius-md);
  margin-top: -1px;
}

.info-left {
  display: flex;
  align-items: center;
  gap: 6px;
}

.rec-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--red);
  animation: pulse-dot 1.2s ease-in-out infinite;
}

.info-label {
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 2px;
  color: var(--red);
}

.info-center {
  display: flex;
  align-items: center;
  gap: 8px;
}

.info-dim {
  font-size: 9px;
  color: var(--text-muted);
  letter-spacing: 1px;
}

.info-value {
  font-size: 10px;
  color: var(--text-secondary);
  font-variant-numeric: tabular-nums;
}

.person-count {
  color: var(--cyan);
  font-weight: 600;
}

.info-sep {
  color: var(--text-muted);
  opacity: 0.3;
  font-size: 10px;
}

.info-right {
  display: flex;
  align-items: center;
  gap: 8px;
}

.score-badge {
  font-size: 12px;
  font-weight: 700;
  font-family: var(--font-mono);
  padding: 1px 6px;
  border-radius: var(--radius-sm);
  border: 1px solid;
}

.score-badge.green {
  color: var(--green);
  border-color: var(--green-dim);
  background: var(--green-glow);
}

.score-badge.yellow {
  color: var(--amber);
  border-color: var(--amber-dim);
  background: var(--amber-glow);
}

.score-badge.red {
  color: var(--red);
  border-color: var(--red-dim);
  background: var(--red-glow);
}
</style>
