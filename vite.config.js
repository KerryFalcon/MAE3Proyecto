import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import { resolve } from 'path'

export default defineConfig({
  // Ensure built assets (including dynamic chunks) are requested under /static/dist/
  base: '/static/dist/',
  plugins: [vue()],
  resolve: {
    alias: {
      '@': resolve(__dirname, 'frontend/js'),     // Nueva ruta del frontend
      '~': resolve(__dirname, 'node_modules'),
    }
  },
  build: {
    outDir: 'archivos_estaticos/dist',            // Nueva carpeta de salida
    rollupOptions: {
      input: {
        app: 'frontend/js/app.js'                 // Nueva ruta de entrada
      }
    },
    manifest: true,
    emptyOutDir: true
  },
  server: {
    host: '127.0.0.1',
    port: 3000,
    hmr: {
      host: 'localhost'
    }
  }
})
