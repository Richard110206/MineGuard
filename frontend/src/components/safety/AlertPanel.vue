<script setup>
import { useAlertsStore } from '../../stores/alerts'

const alertsStore = useAlertsStore()
</script>

<template>
  <div class="alert-panel">
    <div class="panel-header">
      <span class="panel-title">⚠ ALERTS</span>
      <span class="alert-count" v-if="alertsStore.alertCount > 0">{{ alertsStore.alertCount }}</span>
    </div>
    <div class="alert-list" v-if="alertsStore.alerts.length">
      <div
        v-for="alert in alertsStore.alerts.slice(0, 10)"
        :key="alert.id"
        class="alert-card"
        :class="alert.severity"
      >
        <div class="alert-badge">{{ alert.severity === 'critical' ? 'CRIT' : 'WARN' }}</div>
        <div class="alert-content">
          <div class="alert-message">{{ alert.message }}</div>
          <div class="alert-time">{{ formatTime(alert.timestamp) }}</div>
        </div>
      </div>
    </div>
    <div class="alert-empty" v-else>
      <span class="empty-text">NO ACTIVE ALERTS</span>
    </div>
  </div>
</template>

<script>
function formatTime(ts) {
  if (!ts) return ''
  const d = new Date(ts)
  return d.toLocaleTimeString('en-US', { hour12: false, hour: '2-digit', minute: '2-digit', second: '2-digit' })
}
</script>

<style scoped>
.alert-panel {
  background: var(--bg-secondary);
  border: 1px solid var(--border-default);
  border-radius: var(--radius-md);
  padding: 14px;
  max-height: 200px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.panel-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 10px;
}

.panel-title {
  font-family: var(--font-display);
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 2px;
  color: var(--text-muted);
}

.alert-count {
  font-family: var(--font-mono);
  font-size: 10px;
  font-weight: 700;
  color: var(--red);
  background: var(--red-glow);
  padding: 1px 6px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--red-dim);
}

.alert-list {
  flex: 1;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.alert-card {
  display: flex;
  gap: 8px;
  padding: 8px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border-subtle);
  background: var(--bg-tertiary);
  animation: fade-in 0.3s ease;
}

.alert-card.critical {
  border-color: var(--red-dim);
  background: var(--red-glow);
}

.alert-card.warning {
  border-color: var(--amber-dim);
  background: rgba(245, 158, 11, 0.08);
}

.alert-badge {
  font-family: var(--font-display);
  font-size: 8px;
  font-weight: 700;
  letter-spacing: 1px;
  padding: 2px 5px;
  border-radius: 3px;
  flex-shrink: 0;
  align-self: flex-start;
}

.critical .alert-badge {
  color: var(--red);
  background: rgba(239, 68, 68, 0.15);
}

.warning .alert-badge {
  color: var(--amber);
  background: rgba(245, 158, 11, 0.15);
}

.alert-content {
  flex: 1;
  min-width: 0;
}

.alert-message {
  font-size: 10px;
  color: var(--text-primary);
  line-height: 1.4;
  word-break: break-word;
}

.alert-time {
  font-size: 9px;
  color: var(--text-muted);
  font-family: var(--font-mono);
  margin-top: 2px;
}

.alert-empty {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
}

.empty-text {
  font-family: var(--font-display);
  font-size: 9px;
  font-weight: 600;
  letter-spacing: 2px;
  color: var(--text-muted);
  opacity: 0.5;
}

@keyframes fade-in {
  from { opacity: 0; transform: translateY(-4px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>
