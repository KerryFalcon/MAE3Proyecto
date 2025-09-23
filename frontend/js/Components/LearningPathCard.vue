<template>
  <div 
    class="card-hover bg-white rounded-xl shadow-lg overflow-hidden cursor-pointer"
    @click="$emit('click', path)"
  >
    <div class="h-48 bg-gradient-to-br from-yellow-primary to-yellow-600 relative">
      <div class="absolute inset-0 bg-black bg-opacity-20"></div>
      <div class="absolute top-4 left-4">
        <div class="bg-white bg-opacity-20 backdrop-blur-sm rounded-full p-3">
          <i :class="path.icon" class="text-3xl text-white"></i>
        </div>
      </div>
      <div class="absolute top-4 right-4">
        <span class="bg-white bg-opacity-90 text-black px-3 py-1 rounded-full text-sm font-semibold">
          {{ path.difficulty }}
        </span>
      </div>
    </div>
    
    <div class="p-6">
      <h4 class="text-xl font-bold text-black mb-2">{{ path.title }}</h4>
      <p class="text-gray-600 mb-4">{{ path.description }}</p>
      
      <!-- Progress Bar -->
      <div class="mb-4">
        <div class="flex justify-between items-center mb-2">
          <span class="text-sm font-medium text-gray-600">Progreso</span>
          <span class="text-sm font-bold text-yellow-primary">{{ path.progress }}%</span>
        </div>
        <div class="w-full bg-gray-200 rounded-full h-2">
          <div 
            class="yellow-progress h-2 rounded-full transition-all duration-500"
            :style="{ width: path.progress + '%' }"
          ></div>
        </div>
      </div>
      
      <!-- Stats -->
      <div class="flex justify-between items-center text-sm text-gray-500">
        <span>
          <i class="fas fa-book-open mr-1"></i>
          {{ path.lessons }} lecciones
        </span>
        <span>
          <i class="fas fa-clock mr-1"></i>
          {{ path.duration }}
        </span>
        <span>
          <i class="fas fa-users mr-1"></i>
          {{ path.students }} estudiantes
        </span>
      </div>
    </div>
  </div>
</template>

<script setup>
const props = defineProps({
  path: {
    type: Object,
    required: true
  }
})

const emit = defineEmits(['click'])
</script>

<style scoped>
.card-hover {
  transition: all 0.3s ease;
  border: 2px solid transparent;
}

.card-hover:hover {
  border-color: #FFC61B;
  box-shadow: 0 10px 25px rgba(255, 198, 27, 0.2);
  transform: translateY(-5px);
}

.yellow-progress {
  background-color: #FFC61B;
}
</style>