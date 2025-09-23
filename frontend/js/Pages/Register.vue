<template>
  <div class="gradient-bg min-h-screen flex items-center justify-center py-8">
    <div class="max-w-md w-full mx-4">
      <!-- Logo y título -->
      <div class="text-center mb-8">
        <div class="inline-block bg-yellow-primary p-4 rounded-full mb-4 animate-float">
          <i class="fas fa-graduation-cap text-4xl text-black"></i>
        </div>
        <h1 class="text-4xl font-bold text-white mb-2">MAES3</h1>
        <p class="text-yellow-primary text-lg">Únete a la Revolución del Aprendizaje</p>
      </div>

      <!-- Mensajes de error/éxito -->
      <div v-if="flash.success" class="mb-4 p-4 rounded-lg bg-green-100 border border-green-400 text-green-700">
        {{ flash.success }}
      </div>
      
      <div v-if="flash.error" class="mb-4 p-4 rounded-lg bg-red-100 border border-red-400 text-red-700">
        {{ flash.error }}
      </div>

      <!-- Formulario de Registro -->
      <div class="bg-white rounded-2xl shadow-2xl p-8">
        <h2 class="text-2xl font-bold text-center text-gray-800 mb-6">Crear Cuenta</h2>
        
        <form @submit.prevent="submit">
          <div class="space-y-4">
            <!-- Nombre y Apellido -->
            <div class="grid grid-cols-2 gap-4">
              <div>
                <label for="first_name" class="block text-sm font-medium text-gray-700 mb-2">
                  <i class="fas fa-user mr-2 text-yellow-primary"></i>Nombre
                </label>
                <input
                  id="first_name"
                  v-model="form.first_name"
                  type="text"
                  class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-yellow-primary focus:border-yellow-primary transition-colors bg-white text-gray-900 placeholder-gray-400"
                  :class="{ 'border-red-500': errors.first_name }"
                  placeholder="Tu nombre"
                  required
                />
                <div v-if="errors.first_name" class="text-red-500 text-xs mt-1">
                  {{ errors.first_name }}
                </div>
              </div>

              <div>
                <label for="last_name" class="block text-sm font-medium text-gray-700 mb-2">
                  <i class="fas fa-user mr-2 text-yellow-primary"></i>Apellido
                </label>
                <input
                  id="last_name"
                  v-model="form.last_name"
                  type="text"
                  class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-yellow-primary focus:border-yellow-primary transition-colors bg-white text-gray-900 placeholder-gray-400"
                  :class="{ 'border-red-500': errors.last_name }"
                  placeholder="Tu apellido"
                  required
                />
                <div v-if="errors.last_name" class="text-red-500 text-xs mt-1">
                  {{ errors.last_name }}
                </div>
              </div>
            </div>

            <!-- Username -->
            <div>
              <label for="username" class="block text-sm font-medium text-gray-700 mb-2">
                <i class="fas fa-at mr-2 text-yellow-primary"></i>Usuario
              </label>
              <input
                id="username"
                v-model="form.username"
                type="text"
                class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-yellow-primary focus:border-yellow-primary transition-colors bg-white text-gray-900 placeholder-gray-400"
                :class="{ 'border-red-500': errors.username }"
                placeholder="Nombre de usuario"
                required
              />
              <div v-if="errors.username" class="text-red-500 text-sm mt-1">
                {{ errors.username }}
              </div>
            </div>

            <!-- Email -->
            <div>
              <label for="email" class="block text-sm font-medium text-gray-700 mb-2">
                <i class="fas fa-envelope mr-2 text-yellow-primary"></i>Email
              </label>
              <input
                id="email"
                v-model="form.email"
                type="email"
                class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-yellow-primary focus:border-yellow-primary transition-colors bg-white text-gray-900 placeholder-gray-400"
                :class="{ 'border-red-500': errors.email }"
                placeholder="tu@email.com"
                required
              />
              <div v-if="errors.email" class="text-red-500 text-sm mt-1">
                {{ errors.email }}
              </div>
            </div>

            <!-- Password -->
            <div>
              <label for="password1" class="block text-sm font-medium text-gray-700 mb-2">
                <i class="fas fa-lock mr-2 text-yellow-primary"></i>Contraseña
              </label>
              <input
                id="password1"
                v-model="form.password1"
                type="password"
                class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-yellow-primary focus:border-yellow-primary transition-colors bg-white text-gray-900 placeholder-gray-400"
                :class="{ 'border-red-500': errors.password1 }"
                placeholder="Contraseña"
                required
              />
              <div v-if="errors.password1" class="text-red-500 text-sm mt-1">
                {{ errors.password1 }}
              </div>
            </div>

            <!-- Confirm Password -->
            <div>
              <label for="password2" class="block text-sm font-medium text-gray-700 mb-2">
                <i class="fas fa-lock mr-2 text-yellow-primary"></i>Confirmar Contraseña
              </label>
              <input
                id="password2"
                v-model="form.password2"
                type="password"
                class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-yellow-primary focus:border-yellow-primary transition-colors bg-white text-gray-900 placeholder-gray-400"
                :class="{ 'border-red-500': errors.password2 }"
                placeholder="Confirmar contraseña"
                required
              />
              <div v-if="errors.password2" class="text-red-500 text-sm mt-1">
                {{ errors.password2 }}
              </div>
            </div>

            <!-- Submit Button -->
            <button
              type="submit"
              :disabled="form.processing"
              class="w-full yellow-primary py-3 px-4 rounded-lg font-semibold text-black hover:bg-yellow-600 transition-all duration-300 transform hover:scale-105 shadow-lg mt-6 disabled:opacity-50 disabled:cursor-not-allowed"
            >
              <i v-if="form.processing" class="fas fa-spinner fa-spin mr-2"></i>
              <i v-else class="fas fa-user-plus mr-2"></i>
              {{ form.processing ? 'Creando cuenta...' : 'Crear Cuenta' }}
            </button>
          </div>
        </form>

        <!-- Link to Login -->
        <div class="mt-6 text-center">
          <p class="text-gray-600">¿Ya tienes una cuenta?</p>
          <Link 
            href="/auth/login/" 
            class="text-yellow-primary hover:text-yellow-600 font-semibold text-lg transition-colors"
          >
            <i class="fas fa-sign-in-alt mr-1"></i>Iniciar sesión
          </Link>
        </div>
      </div>

      <!-- Footer -->
      <div class="text-center mt-8">
        <p class="text-white text-sm">&copy; 2025 MAES3 - Tu futuro comienza aquí</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { Link, useForm } from '@inertiajs/vue3'

// Props
const props = defineProps({
  errors: Object,
  flash: Object
})

// Form
const form = useForm({
  first_name: '',
  last_name: '',
  username: '',
  email: '',
  password1: '',
  password2: ''
})

// Methods
const submit = () => {
  form.post('/auth/register/', {
    onFinish: () => {
      // Reset password fields on error
      if (Object.keys(props.errors).length > 0) {
        form.password1 = ''
        form.password2 = ''
      }
    }
  })
}
</script>

<style scoped>
.animate-float {
  animation: float 6s ease-in-out infinite;
}

@keyframes float {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-20px); }
}
</style>