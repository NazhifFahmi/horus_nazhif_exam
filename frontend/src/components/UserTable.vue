// ==================== src/components/UserTable.vue ====================
<template>
  <table>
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
      <tr v-for="user in users" :key="user.id">
        <td>{{ user.id }}</td>
        <td>{{ user.username }}</td>
        <td>{{ user.nama }}</td>
        <td>{{ user.email }}</td>
        <td>
          <div class="action-buttons">
            <button class="btn btn-warning" @click="$emit('edit', user)">
              Update
            </button>
            <button class="btn btn-danger" @click="$emit('delete', user)">
              Hapus
            </button>
          </div>
        </td>
      </tr>
    </tbody>
  </table>
</template>

<script>
export default {
  name: 'UserTable',
  props: {
    users: {
      type: Array,
      required: true
    }
  },
  emits: ['edit', 'delete']
}
</script>