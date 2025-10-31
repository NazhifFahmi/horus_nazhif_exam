<template>
  <div class="container">
    <h1>DASHBOARD PENGGUNA</h1>
    
    <div class="search-bar">
      <input
        type="text"
        v-model="searchQuery"
        placeholder="Cari berdasarkan nama atau username..."
      />
      <button class="btn btn-primary" @click="handleSearch">Cari</button>
    </div>
    
    <div v-if="error" class="error-message">{{ error }}</div>
    <div v-if="success" class="success-message">{{ success }}</div>
    
    <table v-if="filteredUsers.length > 0">
      <thead>
        <tr>
          <th>ID</th>
          <th>Username</th>
          <th>Nama Lengkap</th>
          <th>Email</th>
          <th>Aksi</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="user in filteredUsers" :key="user.id">
          <td>{{ user.id }}</td>
          <td>{{ user.username }}</td>
          <td>{{ user.nama }}</td>
          <td>{{ user.email }}</td>
          <td>
            <div class="action-buttons">
              <button class="btn btn-warning" @click="editUser(user)">
                Update
              </button>
              <button class="btn btn-danger" @click="confirmDelete(user)">
                Hapus
              </button>
            </div>
          </td>
        </tr>
      </tbody>
    </table>
    
    <p v-else style="text-align: center; margin-top: 20px; color: #666;">
      Tidak ada data pengguna
    </p>
    
    <div class="button-group" style="margin-top: 30px;">
      <button class="btn btn-secondary" @click="logout">Logout</button>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/store/auth'
import api from '@/services/api'

export default {
  name: 'Dashboard',
  setup() {
    const router = useRouter()
    const authStore = useAuthStore()
    const users = ref([])
    const searchQuery = ref('')
    const error = ref('')
    const success = ref('')
    
    const filteredUsers = computed(() => {
      if (!searchQuery.value) {
        return users.value
      }
      const query = searchQuery.value.toLowerCase()
      return users.value.filter(user => 
        user.username.toLowerCase().includes(query) ||
        user.nama.toLowerCase().includes(query)
      )
    })
    
    const fetchUsers = async () => {
      try {
        error.value = ''
        const response = await api.get('/users')
        users.value = response.data
      } catch (err) {
        error.value = 'Gagal memuat data pengguna'
      }
    }
    
    const handleSearch = () => {
      // Search is reactive, this just triggers any additional logic if needed
    }
    
    const editUser = (user) => {
      router.push({
        name: 'UpdateUser',
        params: { id: user.id },
        state: { user }
      })
    }
    
    const confirmDelete = async (user) => {
      if (confirm(`Apakah Anda yakin ingin menghapus user "${user.nama}"?`)) {
        try {
          await api.delete(`/users/${user.id}`)
          success.value = 'User berhasil dihapus'
          await fetchUsers()
          setTimeout(() => { success.value = '' }, 3000)
        } catch (err) {
          error.value = err.response?.data?.error || 'Gagal menghapus user'
        }
      }
    }
    
    const logout = () => {
      authStore.clearAuth()
      router.push('/login')
    }
    
    onMounted(() => {
      fetchUsers()
    })
    
    return {
      users,
      filteredUsers,
      searchQuery,
      error,
      success,
      handleSearch,
      editUser,
      confirmDelete,
      logout
    }
  }
}
</script>