<template>
  <nav class="navbar">
    <div class="nav-inner">
      <RouterLink to="/" class="nav-brand">
        <span class="brand-icon">⬡</span>
        <span class="brand-text">IA<span class="brand-accent">Histórica</span></span>
      </RouterLink>
      <ul class="nav-links">
        <li><RouterLink to="/" exact-active-class="active">Início</RouterLink></li>
        <li><RouterLink to="/sources" active-class="active">Fontes</RouterLink></li>
        <li><RouterLink to="/topics" active-class="active">Tópicos</RouterLink></li>
        <li><RouterLink to="/authors" active-class="active">Autores</RouterLink></li>
      </ul>
    </div>
  </nav>
</template>

<style scoped>
.navbar {
  position: sticky;
  top: 0;
  z-index: 100;
  background: rgba(8, 8, 18, 0.85);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--border);
}
.nav-inner {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 2rem;
  height: 64px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.nav-brand {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  font-family: var(--font-display);
  font-size: 1.2rem;
  font-weight: 700;
}
.brand-icon { font-size: 1.4rem; color: var(--accent); }
.brand-accent { color: var(--accent-light); }
.nav-links { list-style: none; display: flex; gap: 0.25rem; }
.nav-links a {
  padding: 0.4rem 0.9rem;
  border-radius: 8px;
  font-size: 0.9rem;
  font-weight: 500;
  color: var(--text-secondary);
  transition: all 0.18s;
}
.nav-links a:hover { color: var(--text-primary); background: var(--bg-card); }
.nav-links a.active { color: var(--accent-light); background: rgba(99, 102, 241, 0.12); }
</style>
