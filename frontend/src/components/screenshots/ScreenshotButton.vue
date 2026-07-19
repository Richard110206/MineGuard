<script setup>
import { useScreenshotsStore } from '../../stores/screenshots'
import { useStreamStore } from '../../stores/stream'

const screenshotsStore = useScreenshotsStore()
const streamStore = useStreamStore()

async function capture() {
  if (!streamStore.isRunning) return
  try {
    await screenshotsStore.takeScreenshot()
  } catch (e) {
    // error handled in store
  }
}
</script>

<template>
  <button
    class="screenshot-btn"
    :class="{ disabled: !streamStore.isRunning }"
    @click="capture"
    :disabled="!streamStore.isRunning"
    title="Capture screenshot (Space)"
  >
    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
      <path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/>
      <circle cx="12" cy="13" r="4"/>
    </svg>
    <span>CAPTURE</span>
    <kbd>Space</kbd>
  </button>
</template>

<style scoped>
.screenshot-btn {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px 14px;
  background: var(--bg-tertiary);
  border: 1px solid var(--border-default);
  border-radius: var(--radius-sm);
  color: var(--text-secondary);
  font-family: var(--font-mono);
  font-size: 10px;
  font-weight: 500;
  letter-spacing: 1px;
  cursor: pointer;
  transition: all var(--transition-fast);
}

.screenshot-btn:hover:not(.disabled) {
  background: var(--bg-hover);
  border-color: var(--border-active);
  color: var(--cyan);
}

.screenshot-btn.disabled {
  opacity: 0.35;
  cursor: not-allowed;
}

kbd {
  font-family: var(--font-mono);
  font-size: 9px;
  padding: 1px 5px;
  border-radius: 2px;
  background: var(--bg-primary);
  border: 1px solid var(--border-subtle);
  color: var(--text-muted);
}
</style>
