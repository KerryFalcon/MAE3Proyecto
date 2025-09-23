<template>
  <div class="bg-white rounded-xl shadow-lg p-6 border-l-4 border-yellow-primary">
    <div class="flex items-center justify-between mb-4">
      <div class="flex items-center">
        <div class="bg-yellow-primary p-2 rounded-full mr-3">
          <i :class="goal.icon" class="text-lg text-black"></i>
        </div>
        <div>
          <h4 class="text-lg font-bold text-black">{{ goal.title }}</h4>
          <p class="text-sm text-gray-600">{{ goal.description }}</p>
        </div>
      </div>
      <div class="text-right">
        <p class="text-2xl font-bold text-yellow-primary">{{ goal.current }}/{{ goal.target }}</p>
        <p class="text-xs text-gray-500">{{ goal.unit }}</p>
      </div>
    </div>
    
    <!-- Progress Bar -->
    <div class="mb-4">
      <div class="flex justify-between items-center mb-2">
        <span class="text-sm font-medium text-gray-600">Progreso</span>
        <span class="text-sm font-bold text-yellow-primary">{{ progressPercentage }}%</span>
      </div>
      <div class="w-full bg-gray-200 rounded-full h-3">
        <div 
          class="yellow-progress h-3 rounded-full transition-all duration-700"
          :style="{ width: progressPercentage + '%' }"
        ></div>
      </div>
    </div>
    
    <!-- Days Remaining -->
    <div class="flex justify-between items-center text-sm">
      <span class="text-gray-500">
        <i class="fas fa-calendar-alt mr-1"></i>
        {{ daysRemaining }} días restantes
      </span>
      <button 
        @click="updateProgress"
        class="bg-yellow-primary hover:bg-yellow-600 text-black px-3 py-1 rounded-full text-xs font-semibold transition-colors"
      >
        <i class="fas fa-plus mr-1"></i>Actualizar
      </button>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  goal: {
    type: Object,
    required: true
  }
})

const emit = defineEmits(['update'])

const progressPercentage = computed(() => {
  return Math.min(Math.round((props.goal.current / props.goal.target) * 100), 100)
})

const daysRemaining = computed(() => {
  const now = new Date()
  const target = new Date(props.goal.deadline)
  const diffTime = target - now
  const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24))
  return Math.max(diffDays, 0)
})

const updateProgress = () => {
  // Emit update event to parent
  emit('update', props.goal.id, props.goal.current + 1)
}
</script>

<style scoped>
.yellow-progress {
  background-color: #FFC61B;
}
</style>