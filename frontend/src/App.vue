<template>
  <div id="app-container">
    <header class="main-header">
      <div class="logo">
        <span class="stark-accent">RANSOM</span>BOARD <span class="version">v3.0</span>
      </div>
      <FilterBar @groupChanged="currentGroup = $event" />
    </header>
    <main class="dashboard-content">
      <StatsCards />
      <section class="chart-section">
        <TimelineChart />
      </section>
      <div class="bottom-grid">
        <GroupTable />
        <RecentFeed :selectedGroup="currentGroup" />
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import StatsCards from './components/StatsCards.vue'
import RecentFeed from './components/RecentFeed.vue'
import TimelineChart from './components/TimelineChart.vue'
import FilterBar from './components/FilterBar.vue'
import GroupTable from './components/GroupTable.vue'

const currentGroup = ref('')
</script>

<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;700;900&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
  --bg-dark: #080808;
  --card-bg: rgba(15, 15, 15, 0.8);
  --stark-red: #e62117;
  --stark-gold: #f5af19;
  --border-color: rgba(245, 175, 25, 0.2);
  --text-main: #e0e0e0;
  --text-dim: #707070;
  --glow-red: 0 0 15px rgba(230, 33, 23, 0.4);
  --glow-gold: 0 0 15px rgba(245, 175, 25, 0.3);
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  background-color: var(--bg-dark);
  color: var(--text-main);
  font-family: 'Inter', sans-serif;
  overflow-x: hidden;
  background: linear-gradient(rgba(18, 16, 16, 0) 50%, rgba(0, 0, 0, 0.25) 50%),
              linear-gradient(90deg, rgba(255, 0, 0, 0.05), rgba(0, 255, 0, 0.02), rgba(0, 0, 255, 0.05));
  background-size: 100% 4px, 3px 100%;
}

#app-container {
  min-height: 100vh;
  padding: 20px;
}

.main-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px 0;
  border-bottom: 1px solid var(--stark-red);
  box-shadow: 0 4px 20px -10px var(--stark-red);
  margin-bottom: 30px;
}

.logo {
  font-weight: 900;
  font-size: 1.5rem;
  letter-spacing: 2px;
  text-transform: uppercase;
}

.stark-accent {
  color: var(--stark-red);
}

.version {
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.7rem;
  color: var(--stark-gold);
  vertical-align: super;
}

.dashboard-content {
  display: flex;
  flex-direction: column;
  gap: 25px;
}

.bottom-grid {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 25px;
  align-items: start;
}

.chart-section {
  width: 100%;
}
</style>