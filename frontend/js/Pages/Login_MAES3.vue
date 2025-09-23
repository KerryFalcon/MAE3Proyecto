<template>
  <div class="min-h-screen flex items-center justify-center maes3-gradient-bg">
    <div class="max-w-md w-full mx-4">
      <!-- Logo y título -->
      <div class="text-center mb-8">
        <div class="inline-block p-4 rounded-full mb-4 maes3-float maes3-logo">
          <i class="fas fa-graduation-cap text-4xl"></i>
        </div>
        <h1 class="text-4xl font-bold mb-2 maes3-title">MAES3</h1>
        <p class="text-lg maes3-subtitle">Plataforma de Aprendizaje Personalizado</p>
      </div>

      <!-- Mensajes de error/éxito -->
      <div v-if="flash.success" class="mb-4 p-4 rounded-lg maes3-success">
        {{ flash.success }}
      </div>
      
      <div v-if="flash.error" class="mb-4 p-4 rounded-lg maes3-error-msg">
        {{ flash.error }}
      </div>

      <!-- Formulario de Login -->
      <div class="maes3-card">
        <h2 class="text-2xl font-bold text-center mb-6 maes3-form-title">Iniciar Sesión</h2>
        
        <form @submit.prevent="submit">
          <div class="space-y-6">
            <!-- Username -->
            <div>
              <label for="username" class="block text-sm font-medium text-gray-700 mb-2 maes3-label">
                <i class="fas fa-user"></i>Usuario
              </label>
              <input
                id="username"
                v-model="form.username"
                type="text"
                class="w-full px-4 py-3 border border-gray-300 rounded-lg transition-colors maes3-input"
                :class="{ 'border-red-500': errors.username }"
                placeholder="Nombre de usuario"
                required
              />
              <div v-if="errors.username" class="maes3-error">
                {{ errors.username }}
              </div>
            </div>

            <!-- Password -->
            <div>
              <label for="password" class="block text-sm font-medium text-gray-700 mb-2 maes3-label">
                <i class="fas fa-lock"></i>Contraseña
              </label>
              <input
                id="password"
                v-model="form.password"
                type="password"
                class="w-full px-4 py-3 border border-gray-300 rounded-lg transition-colors maes3-input"
                :class="{ 'border-red-500': errors.password }"
                placeholder="Tu contraseña"
                required
              />
              <div v-if="errors.password" class="maes3-error">
                {{ errors.password }}
              </div>
            </div>

            <!-- Remember me -->
            <div class="flex items-center">
              <label class="flex items-center">
                <input
                  v-model="form.remember"
                  type="checkbox"
                  class="mr-2"
                  style="accent-color: var(--maes3-yellow);"
                />
                <span class="text-sm text-gray-700">Recordarme</span>
              </label>
            </div>

            <!-- Submit button -->
            <button 
              type="submit" 
              class="w-full maes3-btn-primary"
              :disabled="form.processing"
            >
              <i v-if="form.processing" class="fas fa-spinner fa-spin"></i>
              <i v-else class="fas fa-sign-in-alt"></i>
              {{ form.processing ? 'Iniciando...' : 'Iniciar Sesión' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script>
import { useForm } from '@inertiajs/vue3'

export default {
  name: 'Login',
  props: {
    errors: {
      type: Object,
      default: () => ({})
    },
    flash: {
      type: Object,
      default: () => ({})
    }
  },
  setup(props) {
    const form = useForm({
      username: '',
      password: '',
      remember: false
    })

    const submit = () => {
      form.post('/auth/login/', {
        onFinish: () => {
          if (Object.keys(props.errors).length > 0) {
            form.password = ''
          }
        }
      })
    }

    return {
      form,
      submit
    }
  }
}
</script>