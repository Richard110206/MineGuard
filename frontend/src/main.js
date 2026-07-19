import { createApp } from 'vue'
import { createPinia } from 'pinia'
import router from './router'
import App from './App.vue'
import { useAuthStore } from './stores/auth'
import './assets/styles/main.css'

const app = createApp(App)
app.use(createPinia())
app.use(router)

// Restore auth session before mounting
const authStore = useAuthStore()
authStore.init().then(() => {
  app.mount('#app')
})
