<script setup>
import { useStreamStore } from '../../stores/stream'
import { useAuthStore } from '../../stores/auth'
import { useStatisticsStore } from '../../stores/statistics'
import { computed } from 'vue'
import { useRouter } from 'vue-router'
import StreamStatus from '../stream/StreamStatus.vue'

const streamStore = useStreamStore()
const authStore = useAuthStore()
const statsStore = useStatisticsStore()
const router = useRouter()

const headerScoreClass = computed(() => {
  const s = statsStore.safetyScore
  if (s >= 80) return 'score-green'
  if (s >= 50) return 'score-yellow'
  return 'score-red'
})

function handleLogout() {
  authStore.logout()
  router.push('/login')
}
</script>

<template>
  <header class="app-header">
    <div class="header-left">
      <div class="logo-mark">
        <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
          <rect x="1" y="1" width="7" height="7" rx="1" stroke="currentColor" stroke-width="1.5"/>
          <rect x="12" y="1" width="7" height="7" rx="1" stroke="currentColor" stroke-width="1.5"/>
          <rect x="1" y="12" width="7" height="7" rx="1" stroke="currentColor" stroke-width="1.5"/>
          <circle cx="15.5" cy="15.5" r="3" stroke="currentColor" stroke-width="1.5"/>
        </svg>
      </div>
      <div class="brand">
        <span class="brand-name">VISION</span>
        <span class="brand-divider">//</span>
        <span class="brand-sub">YOLO DETECT</span>
      </div>
    </div>
    <div class="header-center">
      <div class="header-tag">
        <span class="tag-dim">WORKERS</span>
        <span class="tag-value">{{ statsStore.personCount }}</span>
      </div>
      <div class="header-sep" />
      <div class="header-tag">
        <span class="tag-dim">SCORE</span>
        <span class="tag-value score" :class="headerScoreClass">{{ statsStore.safetyScore }}</span>
      </div>
      <div class="header-sep" />
      <div class="header-tag">
        <span class="tag-dim">ALERTS</span>
        <span class="tag-value" :class="{ 'alert-active': statsStore.totalAlerts > 0 }">{{ statsStore.totalAlerts }}</span>
      </div>
      <div class="header-sep" />
      <div class="header-tag">
        <span class="tag-dim">MODEL</span>
        <span class="tag-value source-tag">{{ streamStore.modelName.toUpperCase() }}</span>
      </div>
    </div>
    <div class="header-right">
      <StreamStatus />
      <div class="header-sep" />
      <div class="user-info" v-if="authStore.user">
        <span class="user-name">{{ authStore.user.username }}</span>
        <button class="logout-btn" @click="handleLogout" title="Sign out">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/>
            <polyline points="16 17 21 12 16 7"/>
            <line x1="21" y1="12" x2="9" y2="12"/>
          </svg>
        </button>
      </div>
    </div>
  </header>
</template>

<style scoped>
.app-header {
  height: var(--header-height);
  background: var(--bg-secondary);
  border-bottom: 1px solid var(--border-default);
  display: flex;
  align-items: center;
  padding: 0 16px;
  gap: 20px;
  flex-shrink: 0;
  position: relative;
}

.app-header::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  height: 1px;
  background: linear-gradient(90deg, transparent, var(--cyan-dim), transparent);
  opacity: 0.3;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 10px;
}

.logo-mark {
  color: var(--cyan);
  display: flex;
  opacity: 0.9;
}

.brand {
  font-family: var(--font-display);
  display: flex;
  align-items: baseline;
  gap: 6px;
}

.brand-name {
  font-size: 15px;
  font-weight: 700;
  color: var(--text-primary);
  letter-spacing: 2px;
}

.brand-divider {
  color: var(--text-muted);
  font-size: 13px;
  font-weight: 300;
}

.brand-sub {
  font-size: 9px;
  font-weight: 600;
  letter-spacing: 2.5px;
  color: var(--cyan-dim);
}

.header-center {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
}

.header-tag {
  display: flex;
  align-items: center;
  gap: 6px;
  background: var(--bg-tertiary);
  padding: 3px 10px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border-subtle);
}

.tag-dim {
  font-size: 8px;
  font-weight: 600;
  letter-spacing: 1.2px;
  color: var(--text-muted);
}

.tag-value {
  font-size: 10px;
  font-weight: 500;
  color: var(--text-accent);
  font-variant-numeric: tabular-nums;
}

.source-tag {
  max-width: 200px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.score-green { color: var(--green); font-weight: 700; }
.score-yellow { color: var(--amber); font-weight: 700; }
.score-red { color: var(--red); font-weight: 700; }

.alert-active { color: var(--red); font-weight: 700; }

.header-sep {
  width: 1px;
  height: 14px;
  background: var(--border-subtle);
}

.header-right {
  display: flex;
  align-items: center;
  gap: 10px;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 8px;
}

.user-name {
  font-size: 10px;
  font-weight: 500;
  color: var(--text-secondary);
  font-family: var(--font-mono);
}

.logout-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  background: none;
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-sm);
  padding: 4px;
  color: var(--text-muted);
  cursor: pointer;
  transition: all var(--transition-fast);
}

.logout-btn:hover {
  color: var(--red);
  border-color: var(--red-dim);
  background: var(--red-glow);
}
</style>
