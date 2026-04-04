<template>
  <div class="chart-wrapper" v-if="chartData.labels.length > 0">
    <div class="chart-header">
      <span>TEMPORAL_ANALYSIS</span>
      <div class="scan-line"></div>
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
    title: { display: false }
  },
  scales: {
    x: { ticks: { color: '#707070', font: { family: 'JetBrains Mono' } }, grid: { color: 'rgba(255,255,255,0.05)' } },
    y: { ticks: { color: '#707070', font: { family: 'JetBrains Mono' } }, grid: { color: 'rgba(255,255,255,0.05)' } }
  }
}

onMounted(async () => {
  const timeline = await fetchTimeline()
  chartData.value = {
    labels: timeline.map(item => item.month),
    datasets: [{ label: 'Posts', data: timeline.map(item => item.count), backgroundColor: '#e62117' }]
  }
})
</script>

<style scoped>
.chart-wrapper {
  background: var(--card-bg);
  border: 1px solid var(--border-color);
  padding: 15px;
  height: 350px;
  position: relative;
}

.chart-header {
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.7rem;
  color: var(--stark-red);
  margin-bottom: 15px;
  display: flex;
  align-items: center;
  gap: 10px;
}

.scan-line {
  flex-grow: 1;
  height: 1px;
  background: linear-gradient(90deg, var(--stark-red), transparent);
}

.chart-container {
  height: 280px;
  width: 100%;
}
</style>