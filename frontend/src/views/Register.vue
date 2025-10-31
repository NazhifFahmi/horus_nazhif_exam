<template>
  <div class="container form-container">
    <h1>REGISTRASI AKUN</h1>
    
    <div v-if="error" class="error-message">{{ error }}</div>
    <div v-if="success" class="success-message">{{ success }}</div>
    
    <form @submit.prevent="handleRegister">
      <div class="form-group">
        <label for="nama">Nama Lengkap:</label>
        <input
          type="text"
          id="nama"
          v-model="form.nama"
          required
        />
      </div>
      
      <div class="form-group">
        <label for="email">Email:</label>
        <input
          type="email"
          id="email"
          v-model="form.email"
          required
        />
      </div>
      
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
        <button type="submit" class="btn btn-primary">Registrasi</button>
      </div>
    </form>
  </div>
</template>

<script>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import api from '@/services/api'

export default {
  name: 'Register',
  setup() {
    const router = useRouter()
    const form = ref({
      username: '',
      password: '',
      email: '',
      nama: ''
    })
    const error = ref('')
    const success = ref('')
    
    const handleRegister = async () => {
      try {
        error.value = ''
        success.value = ''
        await api.post('/users/register', form.value)
        success.value = 'Registrasi berhasil! Mengalihkan ke halaman login...'
        setTimeout(() => {
          router.push('/login')
        }, 2000)
      } catch (err) {
        error.value = err.response?.data?.error || 'Registrasi gagal'
      }
    }
    
    return { form, error, success, handleRegister }
  }
}
</script>