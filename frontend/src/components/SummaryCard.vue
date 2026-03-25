<template>
  <article class="summary-card">
    <p class="label">{{ label }}</p>
    <p class="value">{{ value }}</p>
    <p class="hint">{{ hint }}</p>
  </article>
</template>

<script setup>
defineProps({
  label: {
    type: String,
    required: true,
  },
  value: {
    type: String,
    required: true,
  },
  hint: {
    type: String,
    required: true,
  },
});
</script>

<style scoped>
.summary-card {
  position: relative;
  overflow: hidden;
  padding: 20px 22px;
  border-radius: 22px;
  background:
    linear-gradient(160deg, rgba(255, 255, 255, 0.94), rgba(244, 248, 252, 0.92));
  border: 1px solid rgba(16, 32, 51, 0.08);
  box-shadow: 0 16px 32px rgba(16, 32, 51, 0.07);
}

.summary-card::after {
  content: '';
  position: absolute;
  inset: auto -36px -36px auto;
  width: 96px;
  height: 96px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(244, 176, 91, 0.2), transparent 72%);
}

.label,
.hint {
  margin: 0;
}

.label {
  font-size: 14px;
  font-weight: 700;
  color: #56708d;
}

.value {
  margin: 12px 0 8px;
  font-size: 30px;
  font-weight: 800;
  color: #102033;
}

.hint {
  font-size: 13px;
  color: #6a7f95;
}
</style>
