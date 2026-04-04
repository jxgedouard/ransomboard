<template>
    <table>
    <thead>
        <tr>
        <th>Groupe</th>
        <th>Posts</th>
        </tr>
    </thead>
    <tbody>
        <tr v-for="group in groups" :key="group.name" @click="selectGroup(group.name)">
        <td>{{ group.name }}</td>
        <td>{{ group.post_count }}</td>
        </tr>
    </tbody>
    </table>
</template>

<script setup>
    import { ref, onMounted } from 'vue'
    import { fetchGroups } from '../api.js'

    const groups = ref([])

    const emit = defineEmits(["groupSelected"])

    const selectGroup = (groupName) => {emit('groupSelected', groupName)}

    onMounted(async () => {
        groups.value = await fetchGroups()
    })
</script>

<style>
  /* Le CSS optionnel */
</style>