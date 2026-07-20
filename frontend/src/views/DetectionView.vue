<script setup>
import { onMounted, onUnmounted } from 'vue'
import AppHeader from '../components/layout/AppHeader.vue'
import VideoCanvas from '../components/stream/VideoCanvas.vue'
import StreamControls from '../components/stream/StreamControls.vue'
import SafetyScoreCard from '../components/safety/SafetyScoreCard.vue'
import AlertPanel from '../components/safety/AlertPanel.vue'
import StatsDashboard from '../components/statistics/StatsDashboard.vue'
import ImageUpload from '../components/safety/ImageUpload.vue'
import ScreenshotButton from '../components/screenshots/ScreenshotButton.vue'
import ScreenshotGallery from '../components/screenshots/ScreenshotGallery.vue'
import { useStreamStore } from '../stores/stream'
import { useScreenshotsStore } from '../stores/screenshots'

const streamStore = useStreamStore()
const screenshotsStore = useScreenshotsStore()

function handleKeydown(e) {
  if (e.code === 'Space' && streamStore.isRunning) {
    e.preventDefault()
    screenshotsStore.takeScreenshot()
  }
}

onMounted(() => {
  window.addEventListener('keydown', handleKeydown)
})

onUnmounted(() => {
  window.removeEventListener('keydown', handleKeydown)
})
</script>

<template>
  <div class="detection-layout">
    <AppHeader />

    <div class="main-content">
      <!-- Left: Video area -->
      <div class="video-area">
        <VideoCanvas />
      </div>

      <!-- Right: Sidebar -->
      <aside class="sidebar">
        <div class="sidebar-scroll">
          <AlertPanel />
          <SafetyScoreCard />
          <StreamControls />
          <StatsDashboard />
          <ImageUpload />
        </div>
      </aside>
    </div>

    <!-- Bottom: Screenshot bar -->
    <footer class="bottom-bar">
      <ScreenshotButton />
      <div class="bar-sep" />
      <div class="gallery-area">
        <ScreenshotGallery />
      </div>
    </footer>
  </div>
</template>

<style scoped>
.detection-layout {
  height: 100vh;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.main-content {
  flex: 1;
  display: flex;
  min-height: 0;
  overflow: hidden;
}

.video-area {
  flex: 1;
  display: flex;
  flex-direction: column;
  padding: 10px;
  padding-right: 5px;
  min-width: 0;
}

.sidebar {
  width: var(--sidebar-width);
  flex-shrink: 0;
  display: flex;
  flex-direction: column;
  border-left: 1px solid var(--border-subtle);
  background: var(--bg-primary);
}

.sidebar-scroll {
  flex: 1;
  overflow-y: auto;
  padding: 10px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.bottom-bar {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 10px 14px;
  background: var(--bg-secondary);
  border-top: 1px solid var(--border-default);
  flex-shrink: 0;
  min-height: 52px;
  position: relative;
}

.bottom-bar::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 1px;
  background: linear-gradient(90deg, transparent, var(--cyan-dim), transparent);
  opacity: 0.2;
}

.bar-sep {
  width: 1px;
  height: 28px;
  background: var(--border-subtle);
  flex-shrink: 0;
}

.gallery-area {
  flex: 1;
  min-width: 0;
  overflow-x: auto;
}

.gallery-area :deep(.gallery-grid) {
  flex-wrap: nowrap;
  grid-template-columns: repeat(auto-fill, minmax(100px, 1fr));
}
</style>
