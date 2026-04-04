<template>
  <div class="feed-container">
    <div class="section-header">
      <h2 class="section-title">Recent incidents</h2>
      <span class="live-badge">Live</span>
    </div>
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
  background: var(--bg-surface);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 20px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--border);
}

.section-title {
  font-size: 0.875rem;
  font-weight: 600;
  color: var(--text-primary);
}

.live-badge {
  font-size: 0.65rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--accent-red);
  background: var(--accent-red-dim);
  border: 1px solid rgba(239, 68, 68, 0.3);
  padding: 2px 8px;
  border-radius: 20px;
  display: flex;
  align-items: center;
  gap: 5px;
}

.live-badge::before {
  content: '';
  display: inline-block;
  width: 5px;
  height: 5px;
  background: var(--accent-red);
  border-radius: 50%;
  animation: pulse 2s ease-in-out infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.3; }
}

.feed-list {
  max-height: 430px;
  overflow-y: auto;
  padding-right: 6px;
}

.feed-list::-webkit-scrollbar { width: 4px; }
.feed-list::-webkit-scrollbar-track { background: transparent; }
.feed-list::-webkit-scrollbar-thumb { background: var(--border); border-radius: 2px; }
.feed-list::-webkit-scrollbar-thumb:hover { background: var(--accent-blue); }

.post-item {
  padding: 11px 0;
  border-bottom: 1px solid var(--border-subtle);
}

.post-item:last-child {
  border-bottom: none;
}

.post-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 6px;
}

.post-group {
  background: var(--accent-red-dim);
  color: var(--accent-red);
  padding: 2px 8px;
  font-size: 0.65rem;
  font-weight: 600;
  border: 1px solid rgba(239, 68, 68, 0.3);
  border-radius: 4px;
  text-transform: uppercase;
  letter-spacing: 0.04em;
}

.post-date {
  color: var(--text-muted);
  font-size: 0.68rem;
  font-family: var(--font-mono);
}

.post-title {
  font-size: 0.83rem;
  font-weight: 400;
  color: var(--text-secondary);
  line-height: 1.4;
}
</style>