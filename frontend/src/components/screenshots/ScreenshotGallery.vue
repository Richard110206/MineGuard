<script setup>
import { onMounted } from 'vue'
import { useScreenshotsStore } from '../../stores/screenshots'

const screenshotsStore = useScreenshotsStore()

onMounted(() => {
  screenshotsStore.fetchScreenshots()
})

function formatTime(iso) {
  if (!iso) return ''
  const d = new Date(iso)
  return d.toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit', second: '2-digit' })
}
</script>

<template>
  <div class="screenshot-gallery">
    <div class="gallery-header">
      <span class="gallery-title">CAPTURES</span>
      <span class="gallery-count" v-if="screenshotsStore.screenshots.length">
        {{ screenshotsStore.screenshots.length }}
      </span>
    </div>
    <div class="gallery-grid" v-if="screenshotsStore.screenshots.length">
      <div
        v-for="shot in screenshotsStore.screenshots"
        :key="shot.id"
        class="gallery-item"
      >
        <img :src="shot.image" :alt="'Screenshot ' + shot.id" loading="lazy" />
        <div class="gallery-item-overlay">
          <span class="gallery-time">{{ formatTime(shot.created_at) }}</span>
        </div>
      </div>
    </div>
    <div v-else class="gallery-empty">
      <span>No captures yet</span>
    </div>
  </div>
</template>

<style scoped>
.screenshot-gallery {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.gallery-header {
  display: flex;
  align-items: center;
  gap: 8px;
}

.gallery-title {
  font-family: var(--font-display);
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 2px;
  color: var(--text-muted);
}

.gallery-count {
  font-size: 9px;
  color: var(--text-accent);
  background: var(--bg-tertiary);
  padding: 1px 6px;
  border-radius: 2px;
  font-variant-numeric: tabular-nums;
}

.gallery-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(120px, 1fr));
  gap: 6px;
}

.gallery-item {
  position: relative;
  border-radius: var(--radius-sm);
  overflow: hidden;
  border: 1px solid var(--border-subtle);
  aspect-ratio: 16/10;
  cursor: pointer;
  transition: border-color var(--transition-fast);
}

.gallery-item:hover {
  border-color: var(--border-active);
}

.gallery-item img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.gallery-item-overlay {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  padding: 4px 6px;
  background: linear-gradient(transparent, rgba(4, 6, 11, 0.85));
  opacity: 0;
  transition: opacity var(--transition-fast);
}

.gallery-item:hover .gallery-item-overlay {
  opacity: 1;
}

.gallery-time {
  font-size: 9px;
  color: var(--text-secondary);
  font-variant-numeric: tabular-nums;
}

.gallery-empty {
  padding: 20px;
  text-align: center;
  color: var(--text-muted);
  font-size: 10px;
  opacity: 0.4;
  border: 1px dashed var(--border-subtle);
  border-radius: var(--radius-sm);
}
</style>
