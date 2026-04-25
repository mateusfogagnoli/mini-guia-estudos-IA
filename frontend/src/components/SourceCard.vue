<template>
  <div class="source-card">
    <div class="card-top">
      <div class="card-meta">
        <span class="badge badge-year">{{ source.year }}</span>
        <span class="badge badge-type">{{ source.type }}</span>
        <span class="badge badge-relevance">{{ source.relevance }}</span>
      </div>
      <div class="topic-dot" :style="{ background: topicColor }"></div>
    </div>

    <h3 class="card-title">{{ source.title }}</h3>
    <p class="card-author">{{ authorName }}</p>
    <p class="card-desc">{{ source.description }}</p>

    <div class="card-footer">
      <span class="topic-label" :style="{ color: topicColor }">{{ topicName }}</span>
      <a :href="source.url" target="_blank" rel="noopener" class="btn-link">
        Acessar fonte →
      </a>
    </div>
  </div>
</template>

<script setup>
const props = defineProps({
  source: Object,
  authors: Array,
  topics: Array,
})

const author = props.authors?.find(a => a.id === props.source.author_id)
const topic = props.topics?.find(t => t.id === props.source.topic_id)
const authorName = author?.name ?? '—'
const topicName = topic?.name ?? '—'
const topicColor = topic?.color ?? 'var(--accent)'
</script>

<style scoped>
.source-card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 1.5rem;
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  transition: all 0.22s;
}
.source-card:hover {
  background: var(--bg-card-hover);
  border-color: var(--border-bright);
  transform: translateY(-2px);
  box-shadow: 0 8px 32px rgba(99, 102, 241, 0.1);
}
.card-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.card-meta { display: flex; gap: 0.4rem; flex-wrap: wrap; }
.topic-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  flex-shrink: 0;
}
.card-title {
  font-family: var(--font-display);
  font-size: 1rem;
  font-weight: 600;
  color: var(--text-primary);
  line-height: 1.4;
}
.card-author {
  font-size: 0.85rem;
  color: var(--accent-light);
  font-weight: 500;
}
.card-desc {
  font-size: 0.875rem;
  color: var(--text-secondary);
  line-height: 1.6;
  flex: 1;
}
.card-footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-top: 0.5rem;
  padding-top: 0.75rem;
  border-top: 1px solid var(--border);
}
.topic-label {
  font-size: 0.78rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.04em;
}
.btn-link {
  font-size: 0.85rem;
  font-weight: 500;
  color: var(--accent-light);
  transition: color 0.15s;
}
.btn-link:hover { color: #fff; }
</style>
