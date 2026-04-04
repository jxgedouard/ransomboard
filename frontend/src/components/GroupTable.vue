<template>
  <div class="table-wrapper">
    <div class="section-header">
      <h2 class="section-title">Threat actors</h2>
      <span class="row-count">{{ groups.length }} groups</span>
    </div>
    <table class="stark-table">
      <thead>
        <tr>
          <th>Group name</th>
          <th>Victims</th>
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
  background: var(--bg-surface);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 20px;
  max-height: 480px;
  overflow-y: auto;
}

.table-wrapper::-webkit-scrollbar { width: 4px; }
.table-wrapper::-webkit-scrollbar-track { background: transparent; }
.table-wrapper::-webkit-scrollbar-thumb { background: var(--border); border-radius: 2px; }
.table-wrapper::-webkit-scrollbar-thumb:hover { background: var(--accent-blue); }

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 16px;
}

.section-title {
  font-size: 0.875rem;
  font-weight: 600;
  color: var(--text-primary);
}

.row-count {
  font-size: 0.72rem;
  color: var(--text-muted);
}

.stark-table {
  width: 100%;
  border-collapse: collapse;
}

th {
  text-align: left;
  font-size: 0.68rem;
  font-weight: 600;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.06em;
  padding: 8px 10px;
  border-bottom: 1px solid var(--border);
}

td {
  padding: 11px 10px;
  border-bottom: 1px solid var(--border-subtle);
  font-size: 0.85rem;
}

tbody tr:hover {
  background: var(--bg-elevated);
  cursor: pointer;
}

tbody tr:last-child td {
  border-bottom: none;
}

.group-name {
  font-weight: 600;
  color: var(--text-primary);
}

.post-count {
  font-family: var(--font-mono);
  font-size: 0.82rem;
  color: var(--text-secondary);
}
</style>