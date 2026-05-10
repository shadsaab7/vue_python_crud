<template>
  <tr>
    <td>{{ product.id }}</td>
    <td>{{ product.name }}</td>
    <td>{{ product.description }}</td>
    <td class="price">
      ${{ product.price }}
    </td>
    <td>
      <span class="qty">
        {{ product.quantity }}
      </span>
    </td>
    <td>
      <button class="edit" @click="$emit('edit')">
        Edit
      </button>

      <button class="delete" @click="$emit('delete')">
        Delete
      </button>
    </td>
  </tr>
</template>

<script setup>
defineProps({
  product: Object,
})

defineEmits(['edit', 'delete'])
</script>

<style scoped>
.price {
  color: #6b4df5;
  font-weight: bold;
}

.qty {
  background: #ececff;
  color: #6b4df5;
  padding: 8px 14px;
  border-radius: 8px;
}

button {
  border: none;
  padding: 10px 16px;
  border-radius: 8px;
  color: white;
  cursor: pointer;
  margin-right: 10px;
}

.edit {
  background: #4a8cff;
}

.delete {
  background: #ff4b4b;
}
</style>