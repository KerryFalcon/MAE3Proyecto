<template>
  <a 
    href="#" 
    class="bg-yellow-primary hover:bg-yellow-600 text-black p-3 rounded-full transition-all hover:scale-110 inline-block"
  >
    <i :class="icon" class="text-xl"></i>
  </a>
</template>

<script setup>
const props = defineProps({
  icon: {
    type: String,
    required: true
  }
})
</script>