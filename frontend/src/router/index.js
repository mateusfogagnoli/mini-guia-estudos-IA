import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import SourcesView from '../views/SourcesView.vue'
import TopicsView from '../views/TopicsView.vue'
import AuthorsView from '../views/AuthorsView.vue'

const routes = [
  { path: '/', component: HomeView },
  { path: '/sources', component: SourcesView },
  { path: '/topics', component: TopicsView },
  { path: '/authors', component: AuthorsView },
]

export default createRouter({
  history: createWebHistory(),
  routes,
})
