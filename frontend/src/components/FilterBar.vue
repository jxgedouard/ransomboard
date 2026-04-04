<template>
  <div class="filter-container">
    <label>Threat Actor</label>
    <select class="stark-select" @change="onGroupChange">
      <option value="">All groups</option>
      <option v-for="group in groups" :key="group.name" :value="group.name">
        {{ group.name }}
      </option>
    </select>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { fetchGroups } from '../api.js'

const groups = ref([])
const emit = defineEmits(['groupChanged'])

const onGroupChange = (event) => {
  emit('groupChanged', event.target.value)
}

onMounted(async () => {
  groups.value = await fetchGroups()
})
</script>

<style scoped>
.filter-container {
  display: flex;
  align-items: center;
  gap: 10px;
}

label {
  font-size: 0.75rem;
  font-weight: 500;
  color: var(--text-secondary);
}

.stark-select {
  background: var(--bg-surface);
  color: var(--text-primary);
  border: 1px solid var(--border);
  border-radius: 6px;
  padding: 6px 12px;
  font-family: 'Inter', sans-serif;
  font-size: 0.8rem;
  outline: none;
  transition: border-color 0.2s, box-shadow 0.2s;
  cursor: pointer;
  min-width: 160px;
}

.stark-select:hover {
  border-color: var(--accent-blue);
}

.stark-select:focus {
  border-color: var(--accent-blue);
  box-shadow: 0 0 0 3px var(--accent-blue-dim);
}

option {
  background: var(--bg-surface);
  color: var(--text-primary);
}
</style>