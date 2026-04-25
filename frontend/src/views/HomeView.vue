<template>
  <div>
    <section class="hero">
      <div class="container">
        <p class="hero-eyebrow">Caderno Temático - Bootcamp Engenharia de Prompts</p>
        <h1 class="hero-title">
          A História da<br />
          <span class="gradient-text">Inteligência Artificial</span>
        </h1>
        <p class="hero-subtitle">
          De Turing a atualidade, uma curadoria de fontes primárias,
          papers e relatórios que moldaram a IA moderna.
        </p>
        <div class="hero-actions">
          <RouterLink to="/sources" class="btn-primary">Ver todas as fontes</RouterLink>
          <RouterLink to="/topics" class="btn-secondary">Explorar por era</RouterLink>
        </div>
      </div>
    </section>

    <section class="timeline-section container">
      <h2 class="section-title">Linha do Tempo</h2>
      <div v-if="loading" class="loading"><div class="spinner"></div></div>
      <div v-else class="timeline">
        <div
          v-for="(topic, i) in topics"
          :key="topic.id"
          class="timeline-item"
          :class="{ reverse: i % 2 !== 0 }"
        >
          <div class="timeline-dot" :style="{ background: topic.color }"></div>
          <div class="timeline-card" :style="{ '--t-color': topic.color }">
            <span class="t-era">{{ topic.era }}</span>
            <h3 class="t-name">{{ topic.name }}</h3>
            <p class="t-desc">{{ topic.description }}</p>
          </div>
        </div>
      </div>
    </section>

    <section class="stats-section">
      <div class="container stats-grid">
        <div class="stat-item">
          <span class="stat-number">{{ sources.length }}</span>
          <span class="stat-label">Fontes curadas</span>
        </div>
        <div class="stat-item">
          <span class="stat-number">{{ topics.length }}</span>
          <span class="stat-label">Eras históricas</span>
        </div>
        <div class="stat-item">
          <span class="stat-number">{{ authors.length }}</span>
          <span class="stat-label">Autores referenciados</span>
        </div>
        <div class="stat-item">
          <span class="stat-number">74</span>
          <span class="stat-label">Anos de história da IA</span>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { api } from '../services/api.js'

const topics = ref([])
const sources = ref([])
const authors = ref([])
const loading = ref(true)

onMounted(async () => {
  const [t, s, a] = await Promise.all([api.getTopics(), api.getSources(), api.getAuthors()])
  topics.value = t
  sources.value = s
  authors.value = a
  loading.value = false
})
</script>

<style scoped>
.hero {
  padding: 6rem 0 4rem;
  background: radial-gradient(ellipse 80% 50% at 50% -10%, rgba(99,102,241,0.15) 0%, transparent 70%);
  text-align: center;
}
.hero-eyebrow {
  font-size: 0.8rem;
  font-weight: 600;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--accent-light);
  margin-bottom: 1.25rem;
}
.hero-title {
  font-family: var(--font-display);
  font-size: clamp(2.5rem, 6vw, 4.5rem);
  font-weight: 700;
  line-height: 1.1;
  margin-bottom: 1.5rem;
}
.gradient-text {
  background: linear-gradient(135deg, var(--accent-light) 0%, #c4b5fd 50%, #f0abfc 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.hero-subtitle {
  font-size: 1.15rem;
  color: var(--text-secondary);
  max-width: 560px;
  margin: 0 auto 2.5rem;
  line-height: 1.7;
}
.hero-actions { display: flex; gap: 1rem; justify-content: center; flex-wrap: wrap; }
.btn-primary {
  padding: 0.75rem 1.75rem;
  background: var(--accent);
  color: #fff;
  border-radius: 10px;
  font-weight: 600;
  font-size: 0.95rem;
  transition: all 0.2s;
}
.btn-primary:hover { background: #4f46e5; transform: translateY(-1px); }
.btn-secondary {
  padding: 0.75rem 1.75rem;
  background: var(--bg-card);
  color: var(--text-primary);
  border-radius: 10px;
  border: 1px solid var(--border);
  font-weight: 600;
  font-size: 0.95rem;
  transition: all 0.2s;
}
.btn-secondary:hover { border-color: var(--border-bright); transform: translateY(-1px); }

.timeline-section { padding: 4rem 0; }
.section-title {
  font-family: var(--font-display);
  font-size: 1.75rem;
  font-weight: 700;
  margin-bottom: 3rem;
  text-align: center;
}
.timeline {
  position: relative;
  display: flex;
  flex-direction: column;
}

.timeline::before {
  content: "";
  position: absolute;
  left: 50%;
  top: 0;
  bottom: 0;
  width: 2px;
  background: var(--border);
  transform: translateX(-50%);
}

.timeline-item {
  display: grid;
  grid-template-columns: 1fr 2rem 1fr;
  align-items: center;
  padding: 2rem 0;
}

.timeline-dot {
  grid-column: 2;
  width: 14px;
  height: 14px;
  border-radius: 50%;
  justify-self: center;
  border: 3px solid var(--bg-primary);
}

.timeline-card {
  grid-column: 1;
  justify-self: end;

  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 1.25rem 1.5rem;
  max-width: 420px;

  border-top: 3px solid var(--t-color);
}

.timeline-item.reverse .timeline-card {
  grid-column: 3;
  justify-self: start;
}

.t-era {
  font-size: 0.75rem;
  font-weight: 600;
  color: var(--t-color);
  text-transform: uppercase;
}

.t-name {
  font-size: 1rem;
  font-weight: 600;
  margin: 0.4rem 0;
}

.t-desc {
  font-size: 0.85rem;
  color: var(--text-secondary);
}
.stats-section {
  background: var(--bg-secondary);
  border-top: 1px solid var(--border);
  border-bottom: 1px solid var(--border);
}
.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  padding: 3rem 2rem;
  gap: 1rem;
}
.stat-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.4rem;
  text-align: center;
}
.stat-number {
  font-family: var(--font-display);
  font-size: 2.5rem;
  font-weight: 700;
  background: linear-gradient(135deg, #f1f5f9, var(--accent-light));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.stat-label { font-size: 0.85rem; color: var(--text-secondary); }

@media (max-width: 768px) {
  .timeline::before { left: 1rem; }
  .timeline-item { grid-template-columns: 2rem 1fr; direction: ltr; }
  .timeline-item .timeline-dot { grid-column: 1; grid-row: 1; }
  .timeline-item .timeline-card { grid-column: 2; grid-row: 1; }
  .timeline-item.reverse { direction: ltr; }
  .stats-grid { grid-template-columns: repeat(2, 1fr); }
}
</style>
