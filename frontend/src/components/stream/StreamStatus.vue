<script setup>
import { useStreamStore } from '../../stores/stream'

const streamStore = useStreamStore()
</script>

<template>
  <div class="stream-status">
    <div class="status-item">
      <span class="status-dot" :class="{ connected: streamStore.wsConnected }" />
      <span class="status-label">WS</span>
    </div>
    <div class="status-divider" />
    <div class="status-item">
      <span class="status-dot" :class="{ connected: streamStore.isRunning }" />
      <span class="status-label">STREAM</span>
    </div>
  </div>
</template>

<style scoped>
.stream-status {
  display: flex;
  align-items: center;
  gap: 10px;
}

.status-item {
  display: flex;
  align-items: center;
  gap: 5px;
}

.status-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--red-dim);
  transition: background var(--transition-base), box-shadow var(--transition-base);
}

.status-dot.connected {
  background: var(--green);
  box-shadow: 0 0 8px rgba(52, 211, 153, 0.5);
  animation: pulse-dot 2s ease-in-out infinite;
}

.status-label {
  font-size: 9px;
  font-weight: 600;
  letter-spacing: 1.2px;
  color: var(--text-muted);
}

.status-divider {
  width: 1px;
  height: 12px;
  background: var(--border-subtle);
}
</style>
