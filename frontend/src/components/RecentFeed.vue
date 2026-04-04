<template>
    <div v-for="post in posts" :key="post.id">
        <p>{{post.group_name}}</p>
        <p>{{post.post_title}}</p>
        <p>{{post.discovered}}</p>
    </div>
</template>

<script setup>
    import { ref, onMounted } from 'vue'
    import { fetchPosts } from '../api.js'

    const posts = ref([])

    onMounted(async () => {
        posts.value = await fetchPosts()
    })
</script>

<style>
  /* Le CSS optionnel */
</style>