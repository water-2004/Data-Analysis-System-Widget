<template>
  <section class="chart-card">
    <div class="chart-header">
      <div>
        <h2>{{ title }}</h2>
        <p>{{ subtitle }}</p>
      </div>
      <slot name="extra" />
    </div>
    <div ref="chartElement" class="chart-body"></div>
  </section>
</template>

<script setup>
import * as echarts from 'echarts';
import {
  nextTick,
  onBeforeUnmount,
  onMounted,
  ref,
  watch,
} from 'vue';


const props = defineProps({
  option: {
    type: Object,
    required: true,
  },
  title: {
    type: String,
    required: true,
  },
  subtitle: {
    type: String,
    default: '',
  },
});

const chartElement = ref(null);
let chartInstance = null;

function resizeChart() {
  if (chartInstance) {
    chartInstance.resize();
  }
}

function renderChart() {
  if (!chartElement.value) {
    return;
  }
  if (!chartInstance) {
    chartInstance = echarts.init(chartElement.value);
  }
  chartInstance.setOption(props.option, true);
}

onMounted(async () => {
  await nextTick();
  renderChart();
  window.addEventListener('resize', resizeChart);
});

watch(
  () => props.option,
  async () => {
    await nextTick();
    renderChart();
  },
  { deep: true },
);

onBeforeUnmount(() => {
  window.removeEventListener('resize', resizeChart);
  if (chartInstance) {
    chartInstance.dispose();
  }
});
</script>

<style scoped>
.chart-card {
  padding: 22px;
  border-radius: 24px;
  background: rgba(255, 255, 255, 0.9);
  border: 1px solid rgba(16, 32, 51, 0.08);
  box-shadow: 0 18px 40px rgba(16, 32, 51, 0.08);
}

.chart-header {
  display: flex;
  justify-content: space-between;
  gap: 16px;
  margin-bottom: 16px;
}

h2 {
  margin: 0;
  font-size: 20px;
  color: #102033;
}

p {
  margin: 6px 0 0;
  font-size: 13px;
  color: #6a7f95;
}

.chart-body {
  width: 100%;
  height: 320px;
}
</style>
