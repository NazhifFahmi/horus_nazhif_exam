<template>
  <div class="container form-container">
    <h1>UPDATE USER</h1>
    
    <div v-if="error" class="error-message">{{ error }}</div>
    <div v-if="success" class="success-message">{{ success }}</div>
    
    <form @submit.prevent="handleUpdate">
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
      
      <div class="button-group">
        <button type="submit" class="btn btn-primary">Update</button>
        <button type="button" class="btn btn-secondary" @click="goBack">
          Kembali
        </button>
      </div>
    </form>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import api from '@/services/api'

export default {
  name: 'UpdateUser',
  setup() {
    const router = useRouter()
    const route = useRoute()
    const form = ref({
      username: '',
      email: '',
      nama: ''
    })
    const error = ref('')
    const success = ref('')
    const userId = ref(null)
    
    const loadUserData = async () => {
      try {
        // Try to get user data from route state first
        if (history.state.user) {
          const user = history.state.user
          form.value = {
            username: user.username,
            email: user.email,
            nama: user.nama
          }
          userId.value = user.id
        } else {
          // If not in state, fetch from API
          userId.value = route.params.id
          const response = await api.get(`/users`)
          const user = response.data.find(u => u.id == userId.value)
          if (user) {
            form.value = {
              username: user.username,
              email: user.email,
              nama: user.nama
            }
          } else {
            error.value = 'User tidak ditemukan'
          }
        }
      } catch (err) {
        error.value = 'Gagal memuat data user'
      }
    }
    
    const handleUpdate = async () => {
      try {
        error.value = ''
        success.value = ''
        await api.put(`/users/${userId.value}`, form.value)
        success.value = 'Data user berhasil diperbarui! Mengalihkan ke dashboard...'
        setTimeout(() => {
          router.push('/dashboard')
        }, 2000)
      } catch (err) {
        error.value = err.response?.data?.error || 'Gagal memperbarui data user'
      }
    }
    
    const goBack = () => {
      router.push('/dashboard')
    }
    
    onMounted(() => {
      loadUserData()
    })
    
    return {
      form,
      error,
      success,
      handleUpdate,
      goBack
    }
  }
}
</script>

