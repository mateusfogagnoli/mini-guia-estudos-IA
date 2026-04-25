<template>
  <div class="container">
    <div class="page-header">
      <h1>Autores & Pesquisadores</h1>
      <p>As mentes que construíram a Inteligência Artificial</p>
    </div>

    <div v-if="loading" class="loading"><div class="spinner"></div></div>
    <div v-else class="grid grid-2">
      <AuthorCard
        v-for="author in authors"
        :key="author.id"
        :author="author"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import AuthorCard from '../components/AuthorCard.vue'
import { api } from '../services/api.js'

const authors = ref([])
const loading = ref(true)

onMounted(async () => {
  authors.value = await api.getAuthors()
  loading.value = false
})
</script>
