<template>
  <div class="min-h-screen bg-gray-50" v-if="!loading">
    <!-- Header -->
    <header class="gradient-bg shadow-lg border-b-4 border-yellow-primary">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between items-center py-6">
          <div class="flex items-center">
            <div class="bg-yellow-primary p-2 rounded-full mr-4 shadow-lg">
              <i class="fas fa-graduation-cap text-2xl text-black"></i>
            </div>
            <h1 class="text-3xl font-bold text-yellow-primary drop-shadow-lg">Maes3</h1>
          </div>
          
          <nav class="hidden md:flex space-x-8 items-center">
            <a href="#" class="nav-link text-white font-semibold">Dashboard</a>
            <a href="#" class="nav-link text-white font-semibold">Rutas</a>
            <a href="#" class="nav-link text-white font-semibold">Progreso</a>
            <a href="#" class="nav-link text-white font-semibold">Perfil</a>
            
            <!-- Usuario y Logout -->
            <div class="flex items-center space-x-4 ml-8 border-l border-yellow-primary pl-8">
              <div class="text-white">
                <span class="text-yellow-primary">Hola,</span> 
                <strong>{{ user.first_name || user.username }}</strong>
              </div>
              <button 
                @click="logout"
                class="bg-red-600 hover:bg-red-700 text-white px-4 py-2 rounded-lg transition-colors font-medium"
              >
                <i class="fas fa-sign-out-alt mr-1"></i>Salir
              </button>
            </div>
          </nav>
        </div>
      </div>
    </header>

    <!-- Welcome Section -->
    <section class="text-center py-16 bg-white">
      <h2 class="text-5xl font-bold text-black mb-6">
        ¡Bienvenido de vuelta, 
        <span class="text-yellow-primary">{{ user.first_name || user.username }}</span>! 🚀
      </h2>
      <p class="text-xl text-gray-600 mb-8 max-w-2xl mx-auto">
        Continúa tu camino hacia el dominio de nuevas habilidades con rutas de aprendizaje 
        personalizadas y potenciadas por IA
      </p>
      <button 
        @click="startLearning"
        class="yellow-primary px-8 py-4 rounded-full text-lg font-semibold hover:scale-105 transform transition-all shadow-lg"
      >
        <i class="fas fa-rocket mr-2"></i>Continuar Aprendiendo
      </button>
    </section>

    <!-- Stats Section -->
    <section class="py-12 bg-gray-100">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="grid grid-cols-1 md:grid-cols-4 gap-6">
          <StatCard
            v-for="stat in stats"
            :key="stat.id"
            :title="stat.title"
            :value="stat.value"
            :icon="stat.icon"
            :change="stat.change"
          />
        </div>
      </div>
    </section>

    <!-- Learning Paths -->
    <section class="py-16 bg-white">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h3 class="text-3xl font-bold text-center text-black mb-12">
          Tus <span class="text-yellow-primary">Rutas de Aprendizaje</span>
        </h3>
        
        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
          <LearningPathCard
            v-for="path in learningPaths"
            :key="path.id"
            :path="path"
            @click="openPath(path)"
          />
        </div>
      </div>
    </section>

    <!-- Weekly Goals -->
    <section class="py-16 bg-gray-50">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h3 class="text-3xl font-bold text-center text-black mb-12">
          <i class="fas fa-target text-yellow-primary mr-3"></i>
          Metas de la Semana
        </h3>
        
        <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
          <WeeklyGoalCard
            v-for="goal in weeklyGoals"
            :key="goal.id"
            :goal="goal"
            @update="updateGoalProgress"
          />
        </div>
      </div>
    </section>

    <!-- Footer -->
    <footer class="bg-black text-white py-12">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="grid grid-cols-1 md:grid-cols-4 gap-8">
          <div class="col-span-2">
            <div class="flex items-center mb-4">
              <div class="bg-yellow-primary p-2 rounded-full mr-3">
                <i class="fas fa-graduation-cap text-xl text-black"></i>
              </div>
              <h4 class="text-2xl font-bold text-yellow-primary">MAES3</h4>
            </div>
            <p class="text-gray-300 mb-4">
              Revolucionando la educación con inteligencia artificial y rutas personalizadas de aprendizaje.
            </p>
            <div class="flex space-x-4">
              <SocialIcon icon="fab fa-twitter" />
              <SocialIcon icon="fab fa-linkedin" />
              <SocialIcon icon="fab fa-github" />
              <SocialIcon icon="fab fa-instagram" />
            </div>
          </div>
          
          <div>
            <h5 class="font-bold text-yellow-primary mb-4">Plataforma</h5>
            <ul class="space-y-2 text-gray-300">
              <li><a href="#" class="hover:text-yellow-primary transition-colors">Rutas de Aprendizaje</a></li>
              <li><a href="#" class="hover:text-yellow-primary transition-colors">Seguimiento de Progreso</a></li>
              <li><a href="#" class="hover:text-yellow-primary transition-colors">IA Personalizada</a></li>
              <li><a href="#" class="hover:text-yellow-primary transition-colors">Comunidad</a></li>
            </ul>
          </div>
          
          <div>
            <h5 class="font-bold text-yellow-primary mb-4">Soporte</h5>
            <ul class="space-y-2 text-gray-300">
              <li><a href="#" class="hover:text-yellow-primary transition-colors">Centro de Ayuda</a></li>
              <li><a href="#" class="hover:text-yellow-primary transition-colors">Documentación</a></li>
              <li><a href="#" class="hover:text-yellow-primary transition-colors">Contacto</a></li>
              <li><a href="#" class="hover:text-yellow-primary transition-colors">Status</a></li>
            </ul>
          </div>
        </div>
        
        <div class="border-t border-yellow-primary mt-8 pt-8 text-center">
          <p class="text-gray-300">
            &copy; {{ currentYear }} MAES3. Transformando el futuro del aprendizaje.
          </p>
        </div>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import axios from 'axios'
import StatCard from '../Components/StatCard.vue'
import LearningPathCard from '../Components/LearningPathCard.vue'
import WeeklyGoalCard from '../Components/WeeklyGoalCard.vue'
import SocialIcon from '../Components/SocialIcon.vue'

// Reactive data
const loading = ref(true)
const user = ref({})
const stats = ref([])
const learningPaths = ref([])
const weeklyGoals = ref([])
const currentYear = computed(() => new Date().getFullYear())

// Methods
const fetchDashboardData = async () => {
  try {
    const response = await axios.get('/api/dashboard/')
    const data = response.data
    
    user.value = data.user
    stats.value = data.stats
    learningPaths.value = data.learningPaths
    weeklyGoals.value = data.weeklyGoals
  } catch (error) {
    console.error('Error fetching dashboard data:', error)
  } finally {
    loading.value = false
  }
}

const startLearning = () => {
  console.log('Starting learning journey...')
}

const openPath = (path) => {
  console.log('Opening learning path:', path.title)
}

const updateGoalProgress = (goalId, progress) => {
  console.log('Updating goal progress:', goalId, progress)
}

const logout = async () => {
  try {
    await axios.post('/auth/logout/')
    window.location.href = '/auth/login/'
  } catch (error) {
    console.error('Logout error:', error)
  }
}

// Lifecycle
onMounted(() => {
  fetchDashboardData()
})
</script>

<style scoped>
/* Component-specific styles can go here if needed */
</style>