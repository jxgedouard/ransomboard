const BASE_URL = "http://localhost:5001"

export async function fetchStats() {
    const response = await fetch(`${BASE_URL}/api/stats`)
    const data = await response.json()
    return data.stats
}

export async function fetchTimeline() {
    const response = await fetch(`${BASE_URL}/api/timeline`)
    const data = await response.json()
    return data.timeline
}

export async function fetchGroups() {
    const response = await fetch(`${BASE_URL}/api/groups`)
    const data = await response.json()
    return data.groups
}

export async function fetchPosts(group=null, limit=null) {
    const params = new URLSearchParams()
    if (group) params.append('group', group)
    if (limit) params.append('limit', limit)
    
    const url = `${BASE_URL}/api/posts?${params.toString()}`
    const response = await fetch(url)
    const data = await response.json()
    return data.posts
}