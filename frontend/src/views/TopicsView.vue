<template>
  <div class="container">
    <div class="page-header">
      <h1>É nossa história</h1>
      <p>A evolução da IA dividida em cinco grandes períodos</p>
    </div>

    <div v-if="loading" class="loading"><div class="spinner"></div></div>
    <div v-else class="grid grid-2">
      <TopicCard
        v-for="topic in topics"
        :key="topic.id"
        :topic="topic"
        :source-count="countForTopic(topic.id)"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import TopicCard from '../components/TopicCard.vue'
import { api } from '../services/api.js'

const topics = ref([])
const sources = ref([])
const loading = ref(true)

onMounted(async () => {
  const [t, s] = await Promise.all([api.getTopics(), api.getSources()])
  topics.value = t
  sources.value = s
  loading.value = false
})

const countForTopic = (id) => sources.value.filter(s => s.topic_id === id).length
</script>
