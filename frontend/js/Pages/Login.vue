<template>
  <div class="min-h-screen flex items-center justify-center bg-gradient-to-br from-yellow-400 via-black to-gray-700">
    <div class="bg-white p-8 rounded-lg shadow-2xl w-full max-w-md">
      <!-- Logo -->
      <div class="text-center mb-8">
        <div class="inline-block bg-yellow-400 rounded-full p-4 mb-4">
          <i class="fas fa-graduation-cap text-4xl text-black"></i>
        </div>
        <h1 class="text-3xl font-bold text-gray-900">MAES3</h1>
        <p class="text-gray-600">Plataforma de Aprendizaje Personalizado</p>
      </div>

      <!-- Mensajes de error/éxito -->
      <div v-if="flash.success" class="mb-4 p-4 rounded-md bg-green-100 border border-green-400 text-green-700">
        {{ flash.success }}
      </div>
      
      <div v-if="flash.error" class="mb-4 p-4 rounded-md bg-red-100 border border-red-400 text-red-700">
        {{ flash.error }}
      </div>

      <!-- Formulario de Login -->
      <form @submit.prevent="submit">
        <div class="mb-4">
          <label for="username" class="block text-sm font-medium text-gray-700 mb-2">
            <i class="fas fa-user text-yellow-500 mr-2"></i>Usuario
          </label>
          <input
            id="username"
            v-model="form.username"
            type="text"
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-yellow-500 focus:border-transparent bg-white text-gray-900 placeholder-gray-400"
            :class="{ 'border-red-500': errors.username }"
            placeholder="Nombre de usuario"
            required
          />
          <div v-if="errors.username" class="text-red-500 text-sm mt-1">
            {{ errors.username }}
          </div>
        </div>

        <div class="mb-4">
          <label for="password" class="block text-sm font-medium text-gray-700 mb-2">
            <i class="fas fa-lock text-yellow-500 mr-2"></i>Contraseña
          </label>
          <input
            id="password"
            v-model="form.password"
            type="password"
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-yellow-500 focus:border-transparent bg-white text-gray-900 placeholder-gray-400"
            :class="{ 'border-red-500': errors.password }"
            placeholder="Tu contraseña"
            required
          />
          <div v-if="errors.password" class="text-red-500 text-sm mt-1">
            {{ errors.password }}
          </div>
        </div>

        <div class="flex items-center mb-6">
          <input
            id="remember"
            v-model="form.remember"
            type="checkbox"
            class="h-4 w-4 text-yellow-600 focus:ring-yellow-500 border-gray-300 rounded"
          />
          <label for="remember" class="ml-2 block text-sm text-gray-700">
            Recordarme
          </label>
        </div>

        <button
          type="submit"
          :disabled="form.processing"
          class="w-full bg-yellow-400 text-black py-2 px-4 rounded-md font-semibold hover:bg-yellow-500 focus:outline-none focus:ring-2 focus:ring-yellow-500 focus:ring-offset-2 transition duration-200 disabled:opacity-50"
        >
          <i v-if="form.processing" class="fas fa-spinner fa-spin mr-2"></i>
          <i v-else class="fas fa-sign-in-alt mr-2"></i>
          {{ form.processing ? 'Iniciando...' : 'Iniciar Sesión' }}
        </button>
      </form>

      <!-- Enlace a crear cuenta -->
      <div class="mt-6 text-center">
        <p class="text-gray-700">¿No tienes cuenta?</p>
        <Link href="/auth/register/" class="text-yellow-primary hover:text-yellow-600 font-semibold">
          Crear cuenta
        </Link>
      </div>
    </div>
  </div>
</template>

<script>
import { useForm, Link } from '@inertiajs/vue3'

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