<template>
    <div v-if="stats">
    <div class="cards">
        <div class="card">
        <h3>Total victimes</h3>
        <p>{{ stats.total_posts }}</p>
        </div>
        <p>{{ stats.total_groups }}</p>
        <p>{{ stats.most_activate_group }}</p>
        <p>{{ stats.post_last_30_days}}</p>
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

<style>
  /* Le CSS optionnel */
</style>