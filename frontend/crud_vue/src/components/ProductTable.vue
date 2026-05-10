<template>
  <div class="card">
    <h2>Products</h2>

    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>NAME</th>
          <th>DESCRIPTION</th>
          <th>PRICE</th>
          <th>QUANTITY</th>
          <th>ACTIONS</th>
        </tr>
      </thead>

      <tbody>
        <ProductRow
          v-for="product in products"
          :key="product.id"
          :product="product"
          @delete="$emit('delete', product.id)"
          @edit="$emit('edit', product)"
        />
      </tbody>
    </table>
  </div>
</template>

<script setup>
import ProductRow from './ProductRow.vue'

defineProps({
  products: Array,
})

defineEmits(['delete', 'edit'])
</script>

<style scoped>
.card {
  background: #f7f7f7;
  padding: 30px;
  border-radius: 20px;
}

table {
  width: 100%;
  border-collapse: collapse;
}

th {
  text-align: left;
  padding: 14px;
  color: #666;
}

td {
  padding: 16px 14px;
  border-top: 1px solid #eee;
}
</style>