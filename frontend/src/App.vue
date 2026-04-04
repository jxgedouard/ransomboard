<template>
  <div id="app">
    <h1>RansomBoard</h1>
    <StatsCards />
    <TimelineChart />
    <FilterBar @groupChanged="currentGroup = $event" />
    <RecentFeed :selectedGroup="currentGroup" />
    <GroupTable /> 
  </div>
</template>

<script setup>
  import StatsCards from './components/StatsCards.vue'
  import RecentFeed from './components/RecentFeed.vue'
  import TimelineChart from './components/TimelineChart.vue'
  import FilterBar from './components/FilterBar.vue'
  import GroupTable from './components/GroupTable.vue'
  import { ref } from 'vue'
  const currentGroup = ref('')
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  background-color: #0f1117;
  color: #e2e8f0;
  font-family: 'Inter', sans-serif;
}
</style>