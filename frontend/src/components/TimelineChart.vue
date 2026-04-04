<template>
    <div v-if="chartData.labels.length > 0" style="height: 400px;">
        <Bar :data="chartData" :options="chartOptions" />
    </div>
</template>

<script setup>
    import { Bar } from 'vue-chartjs'
    import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend } from 'chart.js'
    import { ref, onMounted } from 'vue'
    import { fetchTimeline } from '../api.js'

    ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend)

    const timeline = ref(null)
    const chartData = ref({labels: [], datasets: [{ label: 'Posts', data: [], backgroundColor: '#6366f1' }]})
    const chartOptions = {responsive: true, maintainAspectRatio: false, plugins: {legend: { display: false }, title: { display: true, text: 'Activité ransomware par mois' }}
}

    onMounted(async () => {
        timeline.value = await fetchTimeline()
        const labels = timeline.value.map(item => item.month)
        const data = timeline.value.map(item => item.count)
        chartData.value = {labels: labels, datasets: [{ label: 'Posts', data: data, backgroundColor: '#6366f1' }]}
    })
    
</script>

<style>
</style>