<template>
    <select @change="onGroupChange">
    <option value="">Tous les groupes</option>
    <option v-for="group in groups" :key="group.name" :value="group.name">
        {{ group.name }}
    </option>
    </select>
</template>

<script setup>
    import { ref, onMounted } from 'vue'
    import { fetchGroups } from '../api.js'

    const groups = ref([])
    const emit = defineEmits(['groupChanged'])
    const onGroupChange = (event) => {emit('groupChanged', event.target.value)}

    onMounted(async () => {
        groups.value = await fetchGroups()
    })
</script>

<style>
  /* Le CSS optionnel */
</style>