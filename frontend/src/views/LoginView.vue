<script setup>
import { ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()

const isRegister = ref(false)
const username = ref('')
const password = ref('')
const confirmPassword = ref('')
const errorMsg = ref('')
const loading = ref(false)

async function handleSubmit() {
  errorMsg.value = ''
  loading.value = true

  try {
    if (isRegister.value) {
      if (password.value !== confirmPassword.value) {
        errorMsg.value = 'Passwords do not match'
        loading.value = false
        return
      }
      if (password.value.length < 6) {
        errorMsg.value = 'Password must be at least 6 characters'
        loading.value = false
        return
      }
      await authStore.register(username.value, password.value)
      // Auto-login after registration
      await authStore.login(username.value, password.value)
    } else {
      await authStore.login(username.value, password.value)
    }
    const redirect = route.query.redirect || '/'
    router.push(redirect)
  } catch (err) {
    const detail = err.response?.data
    if (typeof detail === 'object') {
      errorMsg.value = Object.values(detail).flat().join(', ')
    } else {
      errorMsg.value = detail?.detail || err.response?.data?.error || 'Authentication failed'
    }
  } finally {
    loading.value = false
  }
}

function toggleMode() {
  isRegister.value = !isRegister.value
  errorMsg.value = ''
  confirmPassword.value = ''
}
</script>

<template>
  <div class="login-page">
    <div class="login-card">
      <div class="login-header">
        <div class="logo-icon">
          <svg width="32" height="32" viewBox="0 0 20 20" fill="none">
            <rect x="1" y="1" width="7" height="7" rx="1" stroke="currentColor" stroke-width="1.5"/>
            <rect x="12" y="1" width="7" height="7" rx="1" stroke="currentColor" stroke-width="1.5"/>
            <rect x="1" y="12" width="7" height="7" rx="1" stroke="currentColor" stroke-width="1.5"/>
            <circle cx="15.5" cy="15.5" r="3" stroke="currentColor" stroke-width="1.5"/>
          </svg>
        </div>
        <div class="brand">
          <span class="brand-name">VISION</span>
          <span class="brand-divider">//</span>
          <span class="brand-sub">YOLO DETECT</span>
        </div>
      </div>

      <div class="card-title">
        {{ isRegister ? 'CREATE ACCOUNT' : 'SIGN IN' }}
      </div>

      <form @submit.prevent="handleSubmit" class="login-form">
        <div class="form-group">
          <label class="label">Username</label>
          <input
            v-model="username"
            type="text"
            class="input"
            placeholder="Enter username"
            autocomplete="username"
            required
          />
        </div>

        <div class="form-group">
          <label class="label">Password</label>
          <input
            v-model="password"
            type="password"
            class="input"
            placeholder="Enter password"
            autocomplete="current-password"
            required
          />
        </div>

        <div v-if="isRegister" class="form-group">
          <label class="label">Confirm Password</label>
          <input
            v-model="confirmPassword"
            type="password"
            class="input"
            placeholder="Confirm password"
            autocomplete="new-password"
            required
          />
        </div>

        <div v-if="errorMsg" class="error-msg">
          {{ errorMsg }}
        </div>

        <button type="submit" class="submit-btn" :disabled="loading">
          <span v-if="loading" class="btn-loading" />
          <span v-else>{{ isRegister ? 'CREATE ACCOUNT' : 'SIGN IN' }}</span>
        </button>
      </form>

      <div class="toggle-row">
        <span class="toggle-text">
          {{ isRegister ? 'Already have an account?' : "Don't have an account?" }}
        </span>
        <button type="button" class="toggle-btn" @click="toggleMode">
          {{ isRegister ? 'Sign In' : 'Create Account' }}
        </button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.login-page {
  height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--bg-primary);
}

.login-card {
  width: 360px;
  background: var(--bg-secondary);
  border: 1px solid var(--border-default);
  border-radius: var(--radius-md);
  padding: 32px;
  position: relative;
}

.login-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 1px;
  background: linear-gradient(90deg, transparent, var(--cyan-dim), transparent);
  opacity: 0.4;
}

.login-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 24px;
}

.logo-icon {
  color: var(--cyan);
}

.brand {
  display: flex;
  align-items: baseline;
  gap: 6px;
}

.brand-name {
  font-family: var(--font-display);
  font-size: 14px;
  font-weight: 700;
  letter-spacing: 2px;
  color: var(--text-primary);
}

.brand-divider {
  color: var(--text-muted);
  font-size: 12px;
  font-weight: 300;
}

.brand-sub {
  font-family: var(--font-display);
  font-size: 8px;
  font-weight: 600;
  letter-spacing: 2px;
  color: var(--cyan-dim);
}

.card-title {
  font-family: var(--font-display);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 2px;
  color: var(--text-muted);
  margin-bottom: 20px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--border-subtle);
}

.login-form {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.label {
  font-size: 9px;
  font-weight: 600;
  letter-spacing: 1.2px;
  color: var(--text-muted);
}

.input {
  background: var(--bg-tertiary);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-sm);
  padding: 8px 12px;
  font-size: 12px;
  color: var(--text-primary);
  font-family: var(--font-mono);
  outline: none;
  transition: border-color var(--transition-fast);
}

.input::placeholder {
  color: var(--text-muted);
  opacity: 0.5;
}

.input:focus {
  border-color: var(--cyan-dim);
}

.error-msg {
  padding: 6px 10px;
  background: var(--red-glow);
  border: 1px solid rgba(248, 113, 113, 0.2);
  border-radius: var(--radius-sm);
  font-size: 10px;
  color: var(--red);
}

.submit-btn {
  width: 100%;
  padding: 10px;
  font-family: var(--font-display);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 2px;
  border: 1px solid var(--cyan-dim);
  border-radius: var(--radius-sm);
  background: rgba(14, 116, 144, 0.1);
  color: var(--cyan);
  cursor: pointer;
  transition: all var(--transition-fast);
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 36px;
}

.submit-btn:hover:not(:disabled) {
  background: rgba(14, 116, 144, 0.2);
  border-color: var(--cyan);
}

.submit-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-loading {
  width: 12px;
  height: 12px;
  border: 2px solid var(--cyan-dim);
  border-top-color: var(--cyan);
  border-radius: 50%;
  animation: spin 0.6s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.toggle-row {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  margin-top: 18px;
}

.toggle-text {
  font-size: 10px;
  color: var(--text-muted);
}

.toggle-btn {
  background: none;
  border: none;
  color: var(--cyan);
  font-size: 10px;
  font-weight: 600;
  cursor: pointer;
  padding: 0;
  transition: color var(--transition-fast);
}

.toggle-btn:hover {
  color: var(--text-primary);
}
</style>
