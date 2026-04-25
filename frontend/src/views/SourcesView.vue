<template>
  <div class="container">
    <div class="page-header">
      <h1>Fontes e referências</h1>
      <p>Papers, propostas e relatórios que definiram a história da IA</p>
    </div>

    <div class="filters">
      <button
        class="filter-btn"
        :class="{ active: !activeTopicId }"
        @click="activeTopicId = null"
      >Todas</button>
      <button
        v-for="topic in topics"
        :key="topic.id"
        class="filter-btn"
        :class="{ active: activeTopicId === topic.id }"
        :style="activeTopicId === topic.id ? { background: topic.color + '22', borderColor: topic.color, color: topic.color } : {}"
        @click="activeTopicId = topic.id"
      >{{ topic.name }}</button>
    </div>

    <div v-if="loading" class="loading"><div class="spinner"></div></div>
    <div v-else-if="filtered.length === 0" class="error">
      <p>Nenhuma fonte encontrada para este filtro.</p>
    </div>
    <div v-else class="grid grid-3">
      <SourceCard
        v-for="source in filtered"
        :key="source.id"
        :source="source"
        :authors="authors"
        :topics="topics"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import SourceCard from '../components/SourceCard.vue'
import { api } from '../services/api.js'

const sources = ref([])
const topics = ref([])
const authors = ref([])
const loading = ref(true)
const activeTopicId = ref(null)

onMounted(async () => {
  const [s, t, a] = await Promise.all([api.getSources(), api.getTopics(), api.getAuthors()])
  sources.value = s
  topics.value = t
  authors.value = a
  loading.value = false
})

const filtered = computed(() =>
  activeTopicId.value
    ? sources.value.filter(s => s.topic_id === activeTopicId.value)
    : sources.value
)
</script>

<style scoped>
.filters {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-bottom: 0.5rem;
  justify-content: center;
}
.filter-btn {
  padding: 0.4rem 1rem;
  border-radius: 999px;
  font-size: 0.85rem;
  font-weight: 500;
  background: var(--bg-card);
  color: var(--text-secondary);
  border: 1px solid var(--border);
  cursor: pointer;
  transition: all 0.18s;
  font-family: var(--font-sans);
}
.filter-btn:hover { color: var(--text-primary); border-color: var(--border-bright); }
.filter-btn.active { background: rgba(99,102,241,0.15); color: var(--accent-light); border-color: var(--accent); }
</style>
