<template>
  <div class="chart-wrapper" v-if="chartData.labels.length > 0">
    <div class="chart-header">
      <span class="chart-title">Victim timeline</span>
      <span class="chart-subtitle">Monthly claims by ransomware groups</span>
    </div>
    <div class="chart-container">
      <Bar :data="chartData" :options="chartOptions" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Bar } from 'vue-chartjs'
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend } from 'chart.js'
import { fetchTimeline } from '../api.js'

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend)

const chartData = ref({ labels: [], datasets: [{ label: 'Posts', data: [], backgroundColor: '#e62117' }] })

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: { display: false },
    title: { display: false },
    tooltip: {
      backgroundColor: '#1e293b',
      borderColor: '#334155',
      borderWidth: 1,
      titleColor: '#f1f5f9',
      bodyColor: '#94a3b8',
      padding: 10,
      cornerRadius: 6,
    }
  },
  scales: {
    x: {
      ticks: { color: '#475569', font: { family: 'Inter', size: 11 }, maxRotation: 45 },
      grid: { color: 'rgba(51, 65, 85, 0.4)' },
      border: { color: '#334155' }
    },
    y: {
      ticks: { color: '#475569', font: { family: 'Inter', size: 11 } },
      grid: { color: 'rgba(51, 65, 85, 0.4)' },
      border: { color: '#334155' }
    }
  }
}

onMounted(async () => {
  const timeline = await fetchTimeline()
  chartData.value = {
    labels: timeline.map(item => item.month),
    datasets: [{
      label: 'Victims',
      data: timeline.map(item => item.count),
      backgroundColor: 'rgba(59, 130, 246, 0.7)',
      hoverBackgroundColor: '#3b82f6',
      borderRadius: 3,
      borderSkipped: false,
    }]
  }
})
</script>

<style scoped>
.chart-wrapper {
  background: var(--bg-surface);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 20px 24px 16px;
  height: 340px;
}

.chart-header {
  display: flex;
  align-items: baseline;
  gap: 12px;
  margin-bottom: 16px;
}

.chart-title {
  font-size: 0.875rem;
  font-weight: 600;
  color: var(--text-primary);
}

.chart-subtitle {
  font-size: 0.75rem;
  color: var(--text-muted);
}

.chart-container {
  height: 260px;
  width: 100%;
}
</style>