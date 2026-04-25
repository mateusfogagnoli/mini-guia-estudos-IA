<template>
  <div class="topic-card" :style="{ '--topic-color': topic.color }">
    <div class="topic-era">{{ topic.era }}</div>
    <h3 class="topic-name">{{ topic.name }}</h3>
    <p class="topic-desc">{{ topic.description }}</p>
    <div class="topic-bar"></div>
    <div class="topic-count" v-if="sourceCount !== undefined">
      {{ sourceCount }} fonte{{ sourceCount !== 1 ? 's' : '' }}
    </div>
  </div>
</template>

<script setup>
defineProps({
  topic: Object,
  sourceCount: Number,
})
</script>

<style scoped>
.topic-card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 1.75rem;
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  transition: all 0.22s;
  position: relative;
  overflow: hidden;
}
.topic-card::before {
  content: '';
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 3px;
  background: var(--topic-color);
}
.topic-card:hover {
  background: var(--bg-card-hover);
  border-color: var(--topic-color);
  transform: translateY(-2px);
  box-shadow: 0 8px 32px rgba(0,0,0,0.25);
}
.topic-era {
  font-size: 0.78rem;
  font-weight: 600;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--topic-color);
}
.topic-name {
  font-family: var(--font-display);
  font-size: 1.2rem;
  font-weight: 600;
  color: var(--text-primary);
}
.topic-desc {
  font-size: 0.875rem;
  color: var(--text-secondary);
  line-height: 1.6;
  flex: 1;
}
.topic-bar {
  height: 1px;
  background: var(--border);
}
.topic-count {
  font-size: 0.82rem;
  color: var(--text-muted);
  font-weight: 500;
}
</style>
