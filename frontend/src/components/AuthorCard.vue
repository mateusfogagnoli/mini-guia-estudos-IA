<template>
  <div class="author-card">
    <div class="author-avatar">{{ initials }}</div>
    <div class="author-info">
      <h3 class="author-name">{{ author.name }}</h3>
      <p class="author-meta">
        {{ author.nationality }}
        <span v-if="author.born"> · {{ author.born }}{{ author.died ? ` – ${author.died}` : ' – presente' }}</span>
      </p>
      <p class="author-bio">{{ author.bio }}</p>
      <p class="author-work">
        <span class="work-label">Obra principal:</span>
        {{ author.notable_work }}
      </p>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({ author: Object })

const initials = computed(() => {
  const parts = props.author.name.split(' ')
  return parts.length >= 2
    ? (parts[0][0] + parts[1][0]).toUpperCase()
    : parts[0].slice(0, 2).toUpperCase()
})
</script>

<style scoped>
.author-card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 1.75rem;
  display: flex;
  gap: 1.25rem;
  transition: all 0.22s;
}
.author-card:hover {
  background: var(--bg-card-hover);
  border-color: var(--border-bright);
  transform: translateY(-2px);
  box-shadow: 0 8px 32px rgba(99, 102, 241, 0.1);
}
.author-avatar {
  width: 52px;
  height: 52px;
  border-radius: 14px;
  background: linear-gradient(135deg, var(--accent), #818cf8);
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: var(--font-display);
  font-weight: 700;
  font-size: 1.1rem;
  color: #fff;
  flex-shrink: 0;
}
.author-info { display: flex; flex-direction: column; gap: 0.4rem; }
.author-name {
  font-family: var(--font-display);
  font-size: 1.05rem;
  font-weight: 600;
  color: var(--text-primary);
}
.author-meta { font-size: 0.82rem; color: var(--accent-light); font-weight: 500; }
.author-bio {
  font-size: 0.875rem;
  color: var(--text-secondary);
  line-height: 1.6;
}
.author-work {
  font-size: 0.82rem;
  color: var(--text-muted);
  margin-top: 0.25rem;
}
.work-label { color: var(--text-secondary); font-weight: 500; }
</style>
