<template>
  <div class="container form-container">
    <h1>LOGIN</h1>
    
    <div v-if="error" class="error-message">{{ error }}</div>
    
    <form @submit.prevent="handleLogin">
      <div class="form-group">
        <label for="username">Username:</label>
        <input
          type="text"
          id="username"
          v-model="form.username"
          required
        />
      </div>
      
      <div class="form-group">
        <label for="password">Password:</label>
        <input
          type="password"
          id="password"
          v-model="form.password"
          required
        />
      </div>
      
      <div class="button-group">
        <button type="submit" class="btn btn-primary">Login</button>
        <button type="button" class="btn btn-secondary" @click="goToRegister">
          Registrasi
        </button>
      </div>
    </form>
  </div>
</template>

<script>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/store/auth'
import api from '@/services/api'

export default {
  name: 'Login',
  setup() {
    const router = useRouter()
    const authStore = useAuthStore()
    const form = ref({ username: '', password: '' })
    const error = ref('')
    
    const handleLogin = async () => {
      try {
        error.value = ''
        const response = await api.post('/users/login', form.value)
        authStore.setAuth(response.data.token, response.data.user)
        router.push('/dashboard')
      } catch (err) {
        error.value = err.response?.data?.error || 'Login gagal'
      }
    }
    
    const goToRegister = () => {
      router.push('/register')
    }
    
    return { form, error, handleLogin, goToRegister }
  }
}
</script>
