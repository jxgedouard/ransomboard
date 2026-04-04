<template>
  <div class="feed-container">
    <h2 class="section-title">LIVE INCIDENTS</h2>
    <div class="feed-list">
      <div v-for="post in posts" :key="post.id" class="post-item">
        <div class="post-header">
          <span class="post-group">{{ post.group_name }}</span>
          <span class="post-date">{{ post.discovered }}</span>
        </div>
        <div class="post-title">{{ post.post_title }}</div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { fetchPosts } from '../api.js'

const posts = ref([])
const props = defineProps({ selectedGroup: String })

onMounted(async () => {
  posts.value = await fetchPosts(props.selectedGroup)
})

watch(() => props.selectedGroup, async (newGroup) => {
  posts.value = await fetchPosts(newGroup)
})
</script>

<style scoped>
.feed-container {
  background: var(--card-bg);
  border: 1px solid var(--border-color);
  padding: 20px;
}

.section-title {
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.9rem;
  color: var(--stark-gold);
  margin-bottom: 15px;
  border-bottom: 1px solid var(--border-color);
  padding-bottom: 10px;
}

.feed-list {
  max-height: 400px;
  overflow-y: auto;
  padding-right: 10px;
}

.feed-list::-webkit-scrollbar { width: 4px; }
.feed-list::-webkit-scrollbar-thumb { background: var(--stark-red); }

.post-item {
  padding: 12px 0;
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
}

.post-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 5px;
}

.post-group {
  background: rgba(230, 33, 23, 0.1);
  color: var(--stark-red);
  padding: 2px 8px;
  font-size: 0.65rem;
  font-weight: 700;
  border: 1px solid var(--stark-red);
  font-family: 'JetBrains Mono', monospace;
}

.post-date {
  color: var(--text-dim);
  font-size: 0.7rem;
  font-family: 'JetBrains Mono', monospace;
}

.post-title {
  font-size: 0.9rem;
  font-weight: 500;
}
</style>