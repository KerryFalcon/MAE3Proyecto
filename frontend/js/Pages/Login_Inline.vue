<template>
  <div 
    :style="{
      background: 'linear-gradient(135deg, #FFC61B 0%, #000000 50%, #333333 100%)',
      minHeight: '100vh',
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'center',
      fontFamily: 'Inter, Arial, sans-serif',
      margin: '0',
      padding: '0'
    }"
  >
    <div 
      :style="{
        maxWidth: '28rem',
        width: '90%',
        margin: '0 1rem'
      }"
    >
      <!-- Logo y título -->
      <div 
        :style="{
          textAlign: 'center',
          marginBottom: '2rem'
        }"
      >
        <div 
          :style="{
            display: 'inline-block',
            backgroundColor: '#FFC61B',
            borderRadius: '50%',
            padding: '1rem',
            marginBottom: '1rem',
            animation: 'maes3Float 6s ease-in-out infinite'
          }"
        >
          <i 
            class="fas fa-graduation-cap" 
            :style="{
              fontSize: '2.25rem',
              color: '#000000'
            }"
          ></i>
        </div>
        <h1 
          :style="{
            fontSize: '2.25rem',
            fontWeight: 'bold',
            marginBottom: '0.5rem',
            color: '#ffffff',
            textShadow: '2px 2px 4px rgba(0,0,0,0.5)'
          }"
        >MAES3</h1>
        <p 
          :style="{
            fontSize: '1.125rem',
            color: '#FFC61B'
          }"
        >Plataforma de Aprendizaje Personalizado</p>
      </div>

      <!-- Mensajes de error/éxito -->
      <div 
        v-if="flash.success" 
        :style="{
          marginBottom: '1rem',
          padding: '1rem',
          borderRadius: '0.5rem',
          backgroundColor: '#dcfce7',
          border: '1px solid #16a34a',
          color: '#166534'
        }"
      >
        {{ flash.success }}
      </div>
      
      <div 
        v-if="flash.error" 
        :style="{
          marginBottom: '1rem',
          padding: '1rem',
          borderRadius: '0.5rem',
          backgroundColor: '#fee2e2',
          border: '1px solid #dc2626',
          color: '#b91c1c'
        }"
      >
        {{ flash.error }}
      </div>

      <!-- Formulario de Login -->
      <div 
        :style="{
          backgroundColor: '#ffffff',
          borderRadius: '1rem',
          boxShadow: '0 25px 50px rgba(0,0,0,0.25)',
          padding: '2rem'
        }"
      >
        <h2 
          :style="{
            fontSize: '1.5rem',
            fontWeight: 'bold',
            textAlign: 'center',
            marginBottom: '1.5rem',
            color: '#1f2937'
          }"
        >Iniciar Sesión</h2>
        
        <form @submit.prevent="submit">
          <div>
            <!-- Username -->
            <div :style="{ marginBottom: '1.5rem' }">
              <label 
                for="username" 
                :style="{
                  display: 'block',
                  fontSize: '0.875rem',
                  fontWeight: '500',
                  color: '#374151',
                  marginBottom: '0.5rem'
                }"
              >
                <i 
                  class="fas fa-user" 
                  :style="{
                    color: '#FFC61B',
                    marginRight: '0.5rem'
                  }"
                ></i>Usuario
              </label>
              <input
                id="username"
                v-model="form.username"
                type="text"
                :style="{
                  width: '100%',
                  padding: '0.75rem 1rem',
                  border: errors.username ? '1px solid #ef4444' : '1px solid #d1d5db',
                  borderRadius: '0.5rem',
                  fontSize: '1rem',
                  outline: 'none',
                  transition: 'all 0.2s',
                  boxSizing: 'border-box'
                }"
                @focus="$event.target.style.borderColor = '#FFC61B'; $event.target.style.boxShadow = '0 0 0 3px rgba(255, 198, 27, 0.1)'"
                @blur="if (!errors.username) $event.target.style.borderColor = '#d1d5db'; $event.target.style.boxShadow = 'none'"
                placeholder="Nombre de usuario"
                required
              />
              <div 
                v-if="errors.username" 
                :style="{
                  color: '#ef4444',
                  fontSize: '0.875rem',
                  marginTop: '0.25rem'
                }"
              >
                {{ errors.username }}
              </div>
            </div>

            <!-- Password -->
            <div :style="{ marginBottom: '1.5rem' }">
              <label 
                for="password" 
                :style="{
                  display: 'block',
                  fontSize: '0.875rem',
                  fontWeight: '500',
                  color: '#374151',
                  marginBottom: '0.5rem'
                }"
              >
                <i 
                  class="fas fa-lock" 
                  :style="{
                    color: '#FFC61B',
                    marginRight: '0.5rem'
                  }"
                ></i>Contraseña
              </label>
              <input
                id="password"
                v-model="form.password"
                type="password"
                :style="{
                  width: '100%',
                  padding: '0.75rem 1rem',
                  border: errors.password ? '1px solid #ef4444' : '1px solid #d1d5db',
                  borderRadius: '0.5rem',
                  fontSize: '1rem',
                  outline: 'none',
                  transition: 'all 0.2s',
                  boxSizing: 'border-box'
                }"
                @focus="$event.target.style.borderColor = '#FFC61B'; $event.target.style.boxShadow = '0 0 0 3px rgba(255, 198, 27, 0.1)'"
                @blur="if (!errors.password) $event.target.style.borderColor = '#d1d5db'; $event.target.style.boxShadow = 'none'"
                placeholder="Tu contraseña"
                required
              />
              <div 
                v-if="errors.password" 
                :style="{
                  color: '#ef4444',
                  fontSize: '0.875rem',
                  marginTop: '0.25rem'
                }"
              >
                {{ errors.password }}
              </div>
            </div>

            <!-- Remember me -->
            <div 
              :style="{
                display: 'flex',
                alignItems: 'center',
                marginBottom: '1.5rem'
              }"
            >
              <label 
                :style="{
                  display: 'flex',
                  alignItems: 'center',
                  cursor: 'pointer'
                }"
              >
                <input
                  v-model="form.remember"
                  type="checkbox"
                  :style="{
                    marginRight: '0.5rem',
                    accentColor: '#FFC61B'
                  }"
                />
                <span 
                  :style="{
                    fontSize: '0.875rem',
                    color: '#374151'
                  }"
                >Recordarme</span>
              </label>
            </div>

            <!-- Submit button -->
            <button 
              type="submit" 
              :disabled="form.processing"
              :style="{
                width: '100%',
                backgroundColor: '#FFC61B',
                color: '#000000',
                fontWeight: 'bold',
                padding: '0.875rem 1.5rem',
                border: 'none',
                borderRadius: '0.5rem',
                fontSize: '1rem',
                cursor: form.processing ? 'not-allowed' : 'pointer',
                transition: 'all 0.2s',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                gap: '0.5rem',
                opacity: form.processing ? 0.7 : 1
              }"
              @mouseover="!form.processing && ($event.target.style.backgroundColor = '#e6b219', $event.target.style.transform = 'translateY(-1px)', $event.target.style.boxShadow = '0 4px 12px rgba(255, 198, 27, 0.4)')"
              @mouseout="$event.target.style.backgroundColor = '#FFC61B'; $event.target.style.transform = 'none'; $event.target.style.boxShadow = 'none'"
            >
              <i 
                v-if="form.processing" 
                class="fas fa-spinner fa-spin"
              ></i>
              <i 
                v-else 
                class="fas fa-sign-in-alt"
              ></i>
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

<style scoped>
@keyframes maes3Float {
  0%, 100% { 
    transform: translateY(0px); 
  }
  50% { 
    transform: translateY(-20px); 
  }
}
</style>