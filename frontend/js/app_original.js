import { createApp, h } from 'vue'
import { createInertiaApp, router } from '@inertiajs/vue3'
import axios from 'axios'

// Global styles
import 'animate.css'
import '@fortawesome/fontawesome-free/css/all.min.css'
import '../css/app.css'

// Configure axios defaults
axios.defaults.xsrfHeaderName = 'X-CSRFToken'
axios.defaults.xsrfCookieName = 'csrftoken'
axios.defaults.withCredentials = true

// Add CSRF token to all requests
const csrfToken = document.querySelector('meta[name="csrf-token"]')?.getAttribute('content')
if (csrfToken) {
    axios.defaults.headers.common['X-CSRFToken'] = csrfToken
}

// Add request interceptor to handle API base URL
axios.interceptors.request.use((config) => {
    // If URL doesn't start with http, prepend base URL
    if (config.url && !config.url.startsWith('http')) {
        config.url = `${window.location.origin}${config.url}`
    }
    return config
})

// Add response interceptor for error handling
axios.interceptors.response.use(
    response => response,
    error => {
        console.error('API Error:', error.response?.data || error.message)
        return Promise.reject(error)
    }
)

createInertiaApp({
    resolve: (name) => {
        const pages = import.meta.glob('./Pages/**/*.vue', { eager: true })
        
        // Normalize potential namespaced component e.g., 'Auth/Register' -> 'Register'
        const base = typeof name === 'string' ? name.split('/').pop() : name
        let key = `./Pages/${base}.vue`
        let importer = pages[key]
        
        if (!importer && typeof name === 'string') {
            // Try direct path
            const direct = `./Pages/${name}.vue`
            importer = pages[direct]
            if (importer) key = direct
        }
        
        if (!importer) {
            console.warn(`Component not found: ${name}`)
            console.log('Available pages:', Object.keys(pages))
            // Return a fallback component
            return { 
                default: { 
                    template: '<div class="error">Component not found: ' + name + '</div>',
                    render() { return null } 
                } 
            }
        }
        
        return importer.default || importer
    },
    setup({ el, App, props, plugin }) {
        const app = createApp({ render: () => h(App, props) })
            .use(plugin)
            .mount(el)
        
        // Global error handler
        app.config.errorHandler = (error, instance, info) => {
            console.error('Vue Error:', error, info)
        }
        
        return app
    },
    progress: {
        delay: 250,
        color: '#FFC61B', // MAES3 yellow
        includeCSS: true,
        showSpinner: false,
    },
})