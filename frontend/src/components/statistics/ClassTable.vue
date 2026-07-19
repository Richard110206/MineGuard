<script setup>
import { computed } from 'vue'

const props = defineProps({
  classCounts: { type: Object, default: () => ({}) },
})

const sortedEntries = computed(() => {
  return Object.entries(props.classCounts).sort((a, b) => b[1] - a[1])
})

const totalCount = computed(() => {
  return Object.values(props.classCounts).reduce((sum, v) => sum + v, 0)
})
</script>

<template>
  <div class="class-table-wrapper">
    <div class="table-header-bar">
      <span class="table-title">DETECTION CLASSES</span>
      <span class="table-count" v-if="totalCount">{{ totalCount }} total</span>
    </div>
    <div class="table-scroll">
      <table class="class-table" v-if="sortedEntries.length">
        <thead>
          <tr>
            <th>CLASS</th>
            <th>COUNT</th>
            <th>%</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="([cls, count], i) in sortedEntries" :key="cls">
            <td>
              <span class="class-dot" :style="{ background: `hsl(${(i * 47) % 360}, 70%, 55%)` }" />
              {{ cls }}
            </td>
            <td class="num">{{ count }}</td>
            <td class="num pct">{{ totalCount ? ((count / totalCount) * 100).toFixed(1) : 0 }}%</td>
          </tr>
        </tbody>
      </table>
      <div v-else class="table-empty">No classes detected</div>
    </div>
  </div>
</template>

<style scoped>
.class-table-wrapper {
  background: var(--bg-tertiary);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-sm);
  overflow: hidden;
}

.table-header-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 12px;
  border-bottom: 1px solid var(--border-subtle);
}

.table-title {
  font-size: 8px;
  font-weight: 600;
  letter-spacing: 1.4px;
  color: var(--text-muted);
}

.table-count {
  font-size: 9px;
  color: var(--text-accent);
  font-variant-numeric: tabular-nums;
}

.table-scroll {
  max-height: 180px;
  overflow-y: auto;
}

.class-table {
  width: 100%;
  border-collapse: collapse;
}

.class-table th {
  font-size: 8px;
  font-weight: 600;
  letter-spacing: 1.2px;
  color: var(--text-muted);
  text-align: left;
  padding: 6px 12px;
  border-bottom: 1px solid var(--border-subtle);
  background: var(--bg-secondary);
}

.class-table td {
  font-size: 10px;
  color: var(--text-secondary);
  padding: 5px 12px;
  border-bottom: 1px solid var(--border-subtle);
}

.class-table tbody tr:last-child td {
  border-bottom: none;
}

.class-table tbody tr:hover {
  background: var(--bg-hover);
}

.class-dot {
  display: inline-block;
  width: 6px;
  height: 6px;
  border-radius: 50%;
  margin-right: 6px;
  vertical-align: middle;
}

.num {
  font-variant-numeric: tabular-nums;
  text-align: right;
}

.pct {
  color: var(--text-muted);
  font-size: 9px;
}

.table-empty {
  padding: 16px;
  text-align: center;
  color: var(--text-muted);
  font-size: 10px;
  opacity: 0.5;
}
</style>
