<template>
  <div id="app-container">
    <header class="main-header">
      <div class="logo">
        <span class="logo-dot"></span>
        <span class="logo-name">Ransom<span class="logo-highlight">Board</span></span>
        <span class="version">v1.0</span>
      </div>
      <FilterBar @groupChanged="currentGroup = $event" />
    </header>
    <main class="dashboard-content">
      <StatsCards />
      <section class="chart-section">
        <TimelineChart />
      </section>
      <div class="bottom-grid">
        <RecentFeed :selectedGroup="currentGroup" />
        <GroupTable />
      </div>
      <LexiquePanel />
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
import LexiquePanel from './components/LexiquePanel.vue'

const currentGroup = ref('')
</script>

<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
  --bg-base: #0f172a;
  --bg-surface: #1e293b;
  --bg-elevated: #263348;
  --border: #334155;
  --border-subtle: rgba(51, 65, 85, 0.6);
  --accent-blue: #3b82f6;
  --accent-blue-dim: rgba(59, 130, 246, 0.15);
  --accent-red: #ef4444;
  --accent-red-dim: rgba(239, 68, 68, 0.12);
  --accent-amber: #f59e0b;
  --text-primary: #f1f5f9;
  --text-secondary: #94a3b8;
  --text-muted: #475569;
  --font-mono: 'JetBrains Mono', monospace;
}

*, *::before, *::after {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

html, body {
  background-color: var(--bg-base);
  color: var(--text-primary);
  font-family: 'Inter', sans-serif;
  font-size: 14px;
  line-height: 1.5;
  -webkit-font-smoothing: antialiased;
}

#app-container {
  min-height: 100vh;
  padding: 0 24px 32px;
  background-color: var(--bg-base);
}

.main-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px 0 16px;
  border-bottom: 1px solid var(--border);
  margin-bottom: 28px;
}

.logo {
  font-weight: 700;
  font-size: 1.125rem;
  letter-spacing: 0.5px;
  color: var(--text-primary);
  display: flex;
  align-items: center;
  gap: 8px;
}

.logo-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--accent-red);
  box-shadow: 0 0 8px var(--accent-red);
  animation: pulse 2s ease-in-out infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.4; }
}

.logo-name {
  color: var(--text-primary);
}

.logo-highlight {
  color: var(--accent-blue);
}

.version {
  font-family: var(--font-mono);
  font-size: 0.65rem;
  color: var(--text-muted);
  background: var(--bg-surface);
  border: 1px solid var(--border);
  padding: 2px 6px;
  border-radius: 4px;
}

.dashboard-content {
  display: flex;
  flex-direction: column;
  gap: 20px;
  width: 100%;
}

.chart-section {
  width: 100%;
}

.bottom-grid {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 20px;
  align-items: start;
  width: 100%;
}
</style>
