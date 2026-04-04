<template>
  <div v-if="stats" class="stats-grid">
    <div class="stat-card">
      <div class="card-corner"></div>
      <h3>Total victims</h3>
      <p>{{ stats.total_posts }}</p>
    </div>
    <div class="stat-card">
      <div class="card-corner"></div>
      <h3>Active groups</h3>
      <p>{{ stats.total_groups }}</p>
    </div>
    <div class="stat-card">
      <div class="card-corner"></div>
      <h3>Most active group</h3>
      <p>{{ stats.most_activate_group }}</p>
    </div>
    <div class="stat-card">
      <div class="card-corner"></div>
      <h3>Last 30 days</h3>
      <p>{{ stats.post_last_30_days }}</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { fetchStats } from '../api.js'

const stats = ref(null)

onMounted(async () => {
  stats.value = await fetchStats()
})
</script>

<style scoped>
.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
}

.stat-card {
  background: var(--bg-surface);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 20px 24px;
  position: relative;
  transition: border-color 0.2s, background 0.2s;
}

.stat-card:hover {
  border-color: var(--accent-blue);
  background: var(--bg-elevated);
}

.card-corner {
  display: none;
}

h3 {
  font-size: 0.7rem;
  font-weight: 500;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  margin-bottom: 12px;
}

p {
  font-weight: 700;
  font-size: 2rem;
  color: var(--text-primary);
  line-height: 1;
  font-variant-numeric: tabular-nums;
}

.stat-card:first-child p { color: var(--accent-red); }
.stat-card:nth-child(2) p { color: var(--accent-blue); }
.stat-card:nth-child(3) p { color: var(--accent-amber); font-size: 1.4rem; }
.stat-card:nth-child(4) p { color: var(--text-primary); }
</style>