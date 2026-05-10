<template>
  <div class="container">
    <ProductStats :total="products.length" />

    <AddProductForm :product="selectedProduct" @add-product="addProduct" @update-product="updateProduct" />

    <ProductTable
      :products="products"
      @delete="deleteProduct"
      @edit="editProduct"
    />
  </div>
</template>

<script setup>
import { ref, onMounted  } from 'vue'
import ProductStats from '../components/ProductStats.vue'
import AddProductForm from '../components/AddProductForm.vue'
import ProductTable from '../components/ProductTable.vue'
import axios from 'axios'

const products = ref([])
const selectedProduct = ref(null)
// Get API Data
const fetchProducts = async () => {
  try {
    const response = await axios.get(
      'http://127.0.0.1:8000/products'
    )

    products.value = response.data
     console.error(products)
  } catch (error) {
    console.error(error)
  }
}

// Page load
onMounted(() => {
  fetchProducts()
})



const addProduct = async (product) => {
  try {

    const response = await axios.post(
      'http://127.0.0.1:8000/product',
      product
    )
    fetchProducts();
  } catch (error) {
    console.error(error)
  }
}

const deleteProduct = async (id) => {
  try {
    const response = await axios.delete(
      'http://127.0.0.1:8000/product-delete',
      {
        params: {
          id: id
        }
      }
    )

   fetchProducts()

  } catch (error) {
    console.error(error)
  }
}

const updateProduct = async (product) => {
  try {
    const response = await axios.put(
      `http://127.0.0.1:8000/update?id=${product.id}`,
      product
    )

    fetchProducts()

  } catch (error) {
    console.error(error)
  }
}

const editProduct = (product) => {
  selectedProduct.value = product
}
</script>

<style scoped>
.container {
  min-height: 100vh;
  background: linear-gradient(135deg, #5b5de6, #7268f3);
  padding: 30px;
}
</style>