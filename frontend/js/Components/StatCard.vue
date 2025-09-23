<template>
  <div class="stat-card p-6 rounded-xl hover:shadow-xl transition-all">
    <div class="flex items-center">
      <div class="bg-yellow-primary p-3 rounded-full mr-4">
        <i :class="icon" class="text-2xl text-black"></i>
      </div>
      
      <div class="flex-1">
        <h4 class="text-lg font-semibold text-gray-800">{{ title }}</h4>
        <p class="text-3xl font-bold text-black">{{ value }}</p>
        <p 
          :class="changeColor"
          class="text-sm font-medium"
        >
          <i :class="changeIcon" class="mr-1"></i>
          {{ Math.abs(change) }}% vs semana anterior
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  title: String,
  value: [String, Number],
  icon: String,
  change: Number
})

const changeColor = computed(() => {
  return props.change >= 0 ? 'text-green-600' : 'text-red-500'
})

const changeIcon = computed(() => {
  return props.change >= 0 ? 'fas fa-arrow-up' : 'fas fa-arrow-down'
})
</script>

<style scoped>
.stat-card {
  background: white;
  border: 1px solid #e5e7eb;
  transition: all 0.3s ease;
}

.stat-card:hover {
  border-color: #FFC61B;
  transform: translateY(-2px);
}
</style>