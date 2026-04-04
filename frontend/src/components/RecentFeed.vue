<template>
    <div v-for="post in posts" :key="post.id">
        <p>{{post.group_name}}</p>
        <p>{{post.post_title}}</p>
        <p>{{post.discovered}}</p>
    </div>
</template>

<script setup>
    import { ref, onMounted, watch } from 'vue'
    import { fetchPosts } from '../api.js'

    const posts = ref([])
    const props = defineProps({ selectedGroup: String})

    watch(() => props.selectedGroup, async (newGroup) => {
    posts.value = await fetchPosts(newGroup)
    })

    onMounted(async () => {
    posts.value = await fetchPosts(props.selectedGroup)
    })
</script>

<style>
  /* Le CSS optionnel */
</style>