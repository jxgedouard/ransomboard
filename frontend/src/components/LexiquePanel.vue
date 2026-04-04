<template>
  <div class="lexique-wrapper">
    <div class="lexique-header" @click="toggle">
      <span class="header-title">Glossary</span>
      <span class="toggle-icon">{{ isOpen ? '▲' : '▼' }}</span>
    </div>
    <div v-if="isOpen" class="lexique-content">
      <div v-for="term in terms" :key="term.title" class="term-item">
        <span class="term-title">{{ term.title }}</span>
        <span class="term-def">{{ term.definition }}</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const isOpen = ref(false)
const toggle = () => { isOpen.value = !isOpen.value }

const terms = [
  {
    title: "Groupe ransomware",
    definition: "Organisation cybercriminelle qui déploie des logiciels malveillants pour chiffrer les données d'une victime et exiger une rançon en échange de la clé de déchiffrement."
  },
  {
    title: "Post / Revendication",
    definition: "Publication faite par un groupe ransomware sur son site .onion pour revendiquer publiquement une attaque. C'est une tactique de double extorsion : payer ou voir ses données publiées."
  },
  {
    title: "Victime",
    definition: "Organisation (entreprise, hôpital, administration) dont le nom apparaît dans une revendication. La date de découverte est celle où le post a été détecté, pas nécessairement celle de l'attaque."
  },
  {
    title: "Threat Actor",
    definition: "Terme générique désignant tout acteur malveillant — individu ou groupe — impliqué dans une cyberattaque. Les groupes ransomware sont une catégorie de Threat Actors."
  },
  {
    title: "TEMPORAL_ANALYSIS",
    definition: "Graphique montrant le volume de revendications par mois. Les pics indiquent des campagnes d'attaques massives. Un groupe comme LockBit3 a revendiqué jusqu'à 860 victimes en un seul mois."
  },
  {
    title: "Source des données",
    definition: "Les données proviennent du projet open-source ransomwatch (github.com/joshhighet/ransomwatch) qui archive les publications des sites .onion des groupes ransomware."
  }
]
</script>

<style scoped>
.lexique-wrapper {
  background: var(--bg-surface);
  border: 1px solid var(--border);
  border-radius: 8px;
  overflow: hidden;
}

.lexique-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 14px 20px;
  cursor: pointer;
  transition: background 0.15s;
  user-select: none;
}

.lexique-header:hover {
  background: var(--bg-elevated);
}

.header-title {
  font-size: 0.875rem;
  font-weight: 600;
  color: var(--text-primary);
}

.toggle-icon {
  color: var(--text-muted);
  font-size: 0.65rem;
}

.lexique-content {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  border-top: 1px solid var(--border);
}

.term-item {
  padding: 18px 20px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  border-right: 1px solid var(--border-subtle);
  border-bottom: 1px solid var(--border-subtle);
}

.term-item:nth-child(3n) {
  border-right: none;
}

.term-item:nth-last-child(-n+3) {
  border-bottom: none;
}

.term-title {
  font-size: 0.72rem;
  font-weight: 600;
  color: var(--accent-blue);
  text-transform: uppercase;
  letter-spacing: 0.07em;
}

.term-def {
  font-size: 0.8rem;
  color: var(--text-secondary);
  line-height: 1.6;
}
</style>