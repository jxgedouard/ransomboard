<template>
  <div class="table-wrapper">
    <h2 class="section-title">THREAT ACTOR REPOSITORY</h2>
    <table class="stark-table">
      <thead>
        <tr>
          <th>GROUP NAME</th>
          <th>CONFIRMED POSTS</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="group in groups" :key="group.name" @click="selectGroup(group.name)">
          <td class="group-name">{{ group.name }}</td>
          <td class="post-count">{{ group.post_count }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { fetchGroups } from '../api.js'

const groups = ref([])
const emit = defineEmits(['groupSelected'])

const selectGroup = (groupName) => {
  emit('groupSelected', groupName)
}

onMounted(async () => {
  groups.value = await fetchGroups()
})
</script>

<style scoped>
.table-wrapper {
  background: var(--card-bg);
  border: 1px solid var(--border-color);
  padding: 20px;
  max-height: 500px;        
  overflow-y: auto;         
}

.table-wrapper::-webkit-scrollbar { width: 4px; }
.table-wrapper::-webkit-scrollbar-thumb { background: var(--stark-red); }

.section-title {
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.9rem;
  color: var(--stark-gold);
  margin-bottom: 20px;
}

.stark-table {
  width: 100%;
  border-collapse: collapse;
}

th {
  text-align: left;
  font-size: 0.7rem;
  color: var(--text-dim);
  padding: 10px;
  border-bottom: 2px solid var(--stark-red);
}

td {
  padding: 15px 10px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
  font-size: 0.9rem;
}

tr:hover {
  background: rgba(245, 175, 25, 0.05);
  cursor: pointer;
}

.group-name {
  font-weight: 700;
  color: var(--stark-gold);
}

.post-count {
  font-family: 'JetBrains Mono', monospace;
}
</style>