import { createApp } from 'vue'
import Dashboard from './Pages/Dashboard.vue'
import axios from 'axios'

// Global styles
import 'animate.css'
import '@fortawesome/fontawesome-free/css/all.min.css'
import '../css/app.css'

// Configure axios defaults
axios.defaults.withCredentials = true
axios.defaults.baseURL = ''

// CSRF token setup
const token = document.head.querySelector('meta[name="csrf-token"]')
if (token) {
    axios.defaults.headers.common['X-CSRFToken'] = token.content
}

// Create and mount the Vue app
const app = createApp(Dashboard)

// Make axios available globally
app.config.globalProperties.$http = axios
window.axios = axios

app.mount('#app')