<template>
  <div class="card">
    <h2>Add Product</h2>

    <div class="form-grid">
      <input v-model="form.id" placeholder="ID" />
      <input v-model="form.name" placeholder="Name" />
      <input v-model="form.description" placeholder="Description" />
      <input v-model="form.price" placeholder="Price" />
      <input v-model="form.quantity" placeholder="Quantity" />
    </div>

    <button class="add-btn" @click="submitForm">
      {{ product ? 'Update Product' : 'Add Product' }}

    </button>
  </div>
</template>

<script setup>
import { ref, watch } from 'vue'

const props = defineProps({
  product: {
    type: Object,
    default: null
  }
})

const emit = defineEmits(['add-product', 'update-product'])

const form = ref({
  id: null,
  name: '',
  description: '',
  price: '',
  quantity: ''
})


// 👇 THIS IS MOST IMPORTANT (auto fill on edit)
watch(
  () => props.product,
  (newVal) => {
    if (newVal) {
      form.value = { ...newVal }
    }
  },
  { immediate: true }
)


const submitForm = () => {
  if (props.product) {
    emit('update-product', form.value)
  } else {
    emit('add-product', form.value)
  }

  // reset form
  form.value = {
    id: null,
    name: '',
    description: '',
    price: '',
    quantity: ''
  }
}
</script>

<style scoped>
.card {
  background: #f7f7f7;
  padding: 30px;
  border-radius: 20px;
  margin-bottom: 30px;
}

h2 {
  margin-bottom: 20px;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 15px;
}

input {
  padding: 12px;
  border: 1px solid #eee;
  border-radius: 10px;
}

.add-btn {
  margin-top: 20px;
  background: #675cf2;
  color: white;
  border: none;
  padding: 12px 24px;
  border-radius: 10px;
  cursor: pointer;
}
</style>