<template>
  <div v-if="stats" class="stats-grid">
    <div class="stat-card">
      <div class="card-corner"></div>
      <h3>Total victimes</h3>
      <p>{{ stats.total_posts }}</p>
    </div>
    <div class="stat-card">
      <div class="card-corner"></div>
      <h3>Groupes actifs</h3>
      <p>{{ stats.total_groups }}</p>
    </div>
    <div class="stat-card">
      <div class="card-corner"></div>
      <h3>Groupe le plus actif</h3>
      <p>{{ stats.most_activate_group }}</p>
    </div>
    <div class="stat-card">
      <div class="card-corner"></div>
      <h3>Posts 30 derniers jours</h3>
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
  gap: 20px;
}

.stat-card {
  background: var(--card-bg);
  border-left: 3px solid var(--stark-red);
  padding: 20px;
  position: relative;
  transition: transform 0.3s ease;
  overflow: hidden;
  border-top: 1px solid rgba(255, 255, 255, 0.05);
}

.stat-card:hover {
  transform: translateY(-5px);
  background: rgba(30, 30, 30, 0.9);
}

.card-corner {
  position: absolute;
  top: 0;
  right: 0;
  width: 20px;
  height: 20px;
  border-top: 2px solid var(--stark-gold);
  border-right: 2px solid var(--stark-gold);
}

h3 {
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.75rem;
  color: var(--text-dim);
  text-transform: uppercase;
  letter-spacing: 1px;
}

p {
  font-weight: 900;
  font-size: 2rem;
  color: white;
  margin-top: 10px;
  text-shadow: var(--glow-gold);
}
</style>