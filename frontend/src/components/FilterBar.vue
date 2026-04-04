<template>
  <div class="filter-container">
    <label>THREAT_ACTOR:</label>
    <select class="stark-select" @change="onGroupChange">
      <option value="">ALL_NETWORKS</option>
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
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.7rem;
  color: var(--text-dim);
}

.stark-select {
  background: transparent;
  color: white;
  border: 1px solid var(--stark-red);
  padding: 5px 15px;
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.8rem;
  outline: none;
  transition: all 0.3s ease;
  cursor: pointer;
}

.stark-select:hover,
.stark-select:focus {
  box-shadow: var(--glow-red);
  background: rgba(230, 33, 23, 0.1);
}

option {
  background: #1a1a1a;
  color: white;
}
</style>