import { createApp, h } from 'vue'
import { createInertiaApp, router } from '@inertiajs/vue3'
import axios from 'axios'

// Global styles
import 'animate.css'
import '@fortawesome/fontawesome-free/css/all.minimport '../css/app.css'            // Tailwind base, components, utilities
.css'
import '../css/app_maes3.css'  // Usar nuestro CSS personalizado sin Tailwind

// Configure axios defaults
axios.defaults.withCredentials = true
axios.defaults.baseURL = ''

// CSRF token setup
const token = document.head.querySelector('meta[name="csrf-token"]')
if (token) {
    axios.defaults.headers.common['X-CSRFToken'] = token.content
}

// Make axios available globally
w// Provide initial page explicitly from SSR data attribute
const el = document.getElementById('app')
let initialPage = null
try {
  initialPage = el ? JSON.parse(el.dataset.page) : null
} catch (e) {
  console.error('[Inertia] Could not parse initial page JSON', e)
}

createInertiaApp({
  page: initialPage,

tialPage,


createInertiaApp({
    const pages = import.meta.    // Normalize potential namespaced component e.g., 'Auth/Register' -> 'Register'
    const base = typeof name === 'string' ? name.split('/').pop() : name
    let key = `./Pages/${base}.vue`
    let importer = pages[key]
    if (!importer && typeof name === 'string') {
      // Try the original name as-is (in case folders are used)
      const direct = `./Pages/${name}.vue`
      importer = pages[direct]
      if (importer) key = direct
    }
    if (!importer) {
      console.error('[Inertia] Page not found for', name, 'base:', base, 'Available:', Object.keys(pages))
      importer = pages['./Pages/Login.vue']
      key = './Pages/Login.vue'
    }
    console.log('[Inertia] Resolving page:', name, '-> using file key:', key)
es['./Pages/Login.vue']
der() { return null } }
    }
    return importer().then(m => m.default || m)
default : page
s[`./Pages/${name}.vue`]
  },
  setup({ el, App, props, plugin }) {
    createApp({ render: () => h(App, props) })
      .use(plugin)
      .mount(el)
  },
  progress: {
    color: '#4F46E5',
  },
})

// Ensure Django CSRF header is sent on all Inertia requests
const csrfMeta = document.head.querySelector('meta[name="csrf-token"]')
const csrfToken = csrfMeta ? csrfMeta.content : null
if (csrfToken) {
  router.on('before', (event) => {
    event.detail.visit.headers = {
      ...event.detail.visit.headers,
      'X-CSRFToken': csrfToken,
    }
  })
}: {
    color: '#4F46E5',
  },
})axios

app.mount('#app')