<template>
  <section class="filter-panel">
    <div class="filter-group">
      <label for="region">区域</label>
      <select
        id="region"
        :value="modelValue.region"
        @change="handleFieldChange('region', $event.target.value)"
      >
        <option value="">全部区域</option>
        <option
          v-for="option in options.regions"
          :key="option.value"
          :value="option.value"
        >
          {{ option.label }}
        </option>
      </select>
    </div>

    <div class="filter-group">
      <label for="city">城市</label>
      <select
        id="city"
        :value="modelValue.city"
        @change="handleFieldChange('city', $event.target.value)"
      >
        <option value="">全部城市</option>
        <option
          v-for="option in cityOptions"
          :key="option.value"
          :value="option.value"
        >
          {{ option.label }}
        </option>
      </select>
    </div>

    <div class="filter-group">
      <label for="store-type">门店类型</label>
      <select
        id="store-type"
        :value="modelValue.storeType"
        @change="handleFieldChange('storeType', $event.target.value)"
      >
        <option value="">全部类型</option>
        <option
          v-for="option in options.storeTypes"
          :key="option.value"
          :value="option.value"
        >
          {{ option.label }}
        </option>
      </select>
    </div>

    <div class="filter-group">
      <label for="month">月份</label>
      <select
        id="month"
        :value="modelValue.month"
        @change="handleFieldChange('month', $event.target.value)"
      >
        <option value="">全部月份</option>
        <option
          v-for="option in options.months"
          :key="option.value"
          :value="option.value"
        >
          {{ option.label }}
        </option>
      </select>
    </div>

    <div class="actions">
      <button class="primary-button" type="button" @click="$emit('search')">
        条件查询
      </button>
      <button class="ghost-button" type="button" @click="$emit('reset')">
        重置
      </button>
    </div>
  </section>
</template>

<script setup>
import { computed } from 'vue';


const props = defineProps({
  modelValue: {
    type: Object,
    required: true,
  },
  options: {
    type: Object,
    required: true,
  },
});

const emit = defineEmits(['update:modelValue', 'search', 'reset']);

const cityOptions = computed(() => {
  if (!props.modelValue.region) {
    return props.options.cities;
  }
  return props.options.cities.filter(
    (item) => item.regionCode === props.modelValue.region,
  );
});

function handleFieldChange(field, value) {
  const nextValue = {
    ...props.modelValue,
    [field]: value,
  };
  if (field === 'region' && value !== props.modelValue.region) {
    nextValue.city = '';
  }
  emit('update:modelValue', nextValue);
}
</script>

<style scoped>
.filter-panel {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 16px;
  padding: 20px;
  border-radius: 24px;
  background: rgba(255, 255, 255, 0.84);
  border: 1px solid rgba(16, 32, 51, 0.08);
  box-shadow: 0 18px 40px rgba(16, 32, 51, 0.08);
  backdrop-filter: blur(16px);
}

.filter-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

label {
  font-size: 13px;
  font-weight: 700;
  color: #44566c;
}

select {
  min-height: 44px;
  padding: 10px 12px;
  border: 1px solid rgba(16, 32, 51, 0.12);
  border-radius: 14px;
  background: #f8fafc;
  color: #102033;
}

.actions {
  display: flex;
  align-items: end;
  gap: 12px;
}

.primary-button,
.ghost-button {
  min-height: 44px;
  padding: 0 18px;
  border-radius: 14px;
  border: none;
  cursor: pointer;
  transition: transform 160ms ease, box-shadow 160ms ease;
}

.primary-button {
  color: #ffffff;
  background: linear-gradient(135deg, #1459b8 0%, #0b7e91 100%);
  box-shadow: 0 12px 24px rgba(20, 89, 184, 0.26);
}

.ghost-button {
  color: #1459b8;
  background: rgba(20, 89, 184, 0.08);
}

.primary-button:hover,
.ghost-button:hover {
  transform: translateY(-1px);
}

@media (max-width: 980px) {
  .filter-panel {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .actions {
    align-items: stretch;
  }
}

@media (max-width: 640px) {
  .filter-panel {
    grid-template-columns: 1fr;
  }
}
</style>
