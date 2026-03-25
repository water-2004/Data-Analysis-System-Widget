<template>
  <section v-if="!isAuthenticated" class="auth-shell">
    <div class="auth-hero">
      <p class="eyebrow">Store Data Insight</p>
      <h1>门店数据可视化分析系统</h1>
      <p class="auth-copy">
        登录后进入带左侧侧边栏的分析平台，统一查看系统首页、可视化大屏、门店选址价值分析等模块。
      </p>
      <div class="feature-list">
        <article class="feature-card">
          <strong>模块化导航</strong>
          <p>侧边栏已预留系统首页、用户管理、门店管理和多个分析页面。</p>
        </article>
        <article class="feature-card">
          <strong>统一数据接口</strong>
          <p>图表页复用同一套后端接口，后续接真实数据时不用重写前端结构。</p>
        </article>
        <article class="feature-card">
          <strong>论文展示友好</strong>
          <p>当前版本更适合做答辩演示和论文截图，而不是只显示单个大屏。</p>
        </article>
      </div>
    </div>

    <div class="login-panel">
      <p class="eyebrow">Platform Login</p>
      <h2>账号登录</h2>
      <p class="login-copy">先用演示账号进入系统，后续可以再替换为数据库用户认证。</p>
      <form class="login-form" @submit.prevent="handleLogin">
        <label class="field-group" for="username">
          <span>用户名</span>
          <input id="username" v-model="loginForm.username" type="text" placeholder="请输入用户名" />
        </label>
        <label class="field-group" for="password">
          <span>密码</span>
          <input id="password" v-model="loginForm.password" type="password" placeholder="请输入密码" />
        </label>
        <button class="primary-button" type="submit" :disabled="authLoading">
          {{ authLoading ? '正在登录...' : '登录系统' }}
        </button>
      </form>
      <p class="login-hint">演示账号：admin / Admin@123456</p>
      <p v-if="authErrorMessage" class="error-text">{{ authErrorMessage }}</p>
    </div>
  </section>

  <section v-else class="app-shell">
    <aside class="sidebar" :class="{ 'sidebar-open': mobileMenuOpen }">
      <div class="sidebar-profile">
        <div class="avatar-circle">{{ sessionUser.avatarText }}</div>
        <strong>{{ sessionUser.displayName }}</strong>
        <span>{{ sessionUser.roleName }}</span>
      </div>

      <nav class="menu-list">
        <button
          class="menu-item menu-home"
          :class="{ 'menu-item-active': activePage === 'home' }"
          type="button"
          @click="selectPage('home')"
        >
          <span class="menu-icon">HM</span>
          <span class="menu-text">
            <strong>系统首页</strong>
          </span>
        </button>

        <div
          v-for="group in sidebarGroups"
          :key="group.key"
          class="menu-group"
          :class="{
            'menu-group-open': isGroupExpanded(group.key),
            'menu-group-active': groupHasActivePage(group),
          }"
        >
          <button class="menu-group-trigger" type="button" @click="toggleGroup(group.key)">
            <span class="menu-icon">{{ group.icon }}</span>
            <span class="menu-label">{{ group.label }}</span>
            <span class="menu-arrow">{{ isGroupExpanded(group.key) ? 'v' : '>' }}</span>
          </button>

          <div v-show="isGroupExpanded(group.key)" class="submenu-list">
            <button
              v-for="child in group.children"
              :key="child.pageKey"
              class="submenu-item"
              :class="{ 'submenu-item-active': child.pageKey === activePage }"
              type="button"
              @click="selectPage(child.pageKey)"
            >
              {{ child.label }}
            </button>
          </div>
        </div>
      </nav>

      <button class="ghost-button sidebar-logout" type="button" @click="handleLogout">
        退出登录
      </button>
    </aside>

    <div class="workspace-shell">
      <header class="topbar">
        <button class="ghost-button menu-toggle" type="button" @click="mobileMenuOpen = !mobileMenuOpen">
          菜单
        </button>
        <div class="page-heading">
          <p>{{ currentPage.category }}</p>
          <h1>{{ currentPage.label }}</h1>
          <span>{{ currentPage.description }}</span>
        </div>
        <div class="topbar-meta">
          <span>{{ currentDateLabel }}</span>
          <strong>{{ sessionUser.displayName }}</strong>
        </div>
      </header>

      <main class="workspace-content">
        <template v-if="activePage === 'home'">
          <section class="summary-grid">
            <SummaryCard label="覆盖门店" :value="formatInteger(dashboard.summary.totalStores)" hint="系统首页聚合指标" />
            <SummaryCard label="累计营收" :value="`${formatCurrency(dashboard.summary.totalRevenue)} 万元`" hint="当前样例数据总营收" />
            <SummaryCard label="累计客流" :value="formatInteger(dashboard.summary.totalCustomerFlow)" hint="用于展示经营规模" />
            <SummaryCard label="平均满意度" :value="`${dashboard.summary.averageSatisfaction || 0}%`" hint="服务质量整体评分" />
          </section>

          <section class="module-grid">
            <article v-for="item in homeModules" :key="item.key" class="module-card">
              <div class="module-top">
                <span class="menu-icon">{{ item.icon }}</span>
                <strong>{{ item.label }}</strong>
              </div>
              <p>{{ item.description }}</p>
              <button class="ghost-button" type="button" @click="selectPage(item.key)">进入模块</button>
            </article>
          </section>

          <section class="page-grid">
            <DashboardChart :option="trendOption" title="区域经营走势总览" subtitle="首页概览页展示各区域月度营业额变化。" />
            <section class="panel-card">
              <div class="panel-header">
                <div>
                  <h2>区域经营摘要</h2>
                  <p>按累计营收自动聚合后的区域表现。</p>
                </div>
              </div>
              <div class="compact-list">
                <div v-for="item in regionPerformance" :key="item.name" class="compact-row">
                  <span>{{ item.name }}</span>
                  <strong>{{ formatCurrency(item.total) }} 万元</strong>
                </div>
              </div>
            </section>
          </section>
        </template>

        <template v-else-if="activePage === 'visualization'">
          <FilterPanel v-model="filters" :options="filterOptions" @search="loadDashboard" @reset="resetFilters" />
          <section class="summary-grid">
            <SummaryCard label="门店总量" :value="formatInteger(dashboard.summary.totalStores)" hint="筛选范围内的门店数量" />
            <SummaryCard label="营业额" :value="`${formatCurrency(dashboard.summary.totalRevenue)} 万元`" hint="用于反映整体经营规模" />
            <SummaryCard label="客流量" :value="formatInteger(dashboard.summary.totalCustomerFlow)" hint="按样例数据聚合后的客流" />
            <SummaryCard label="满意度" :value="`${dashboard.summary.averageSatisfaction || 0}%`" hint="筛选结果内的平均满意度" />
          </section>
          <section class="chart-grid">
            <DashboardChart class="wide-card" :option="heatmapOption" title="区域与门店类型热力图" subtitle="用于观察不同区域在各类门店上的营收热度" />
            <DashboardChart :option="scatterOption" title="城市经营表现散点图" subtitle="横轴为客流量，纵轴为营业额" />
            <DashboardChart :option="stackedBarOption" title="区域门店结构堆叠图" subtitle="展示不同区域在各门店类型上的数量分布" />
            <DashboardChart class="wide-card" :option="trendOption" title="区域营业额趋势" subtitle="按月份查看各区域经营走势" />
          </section>
          <section class="panel-card">
            <div class="panel-header">
              <div>
                <h2>城市经营排行</h2>
                <p>用于补充多维数据分析结果明细。</p>
              </div>
              <button class="ghost-button" type="button" @click="loadDashboard">刷新数据</button>
            </div>
            <div class="basic-table">
              <div class="basic-table-row basic-table-head">
                <span>排名</span>
                <span>城市</span>
                <span>区域</span>
                <span>营业额(万元)</span>
                <span>客流量</span>
                <span>门店数</span>
              </div>
              <div v-for="item in dashboard.ranking" :key="item.rank" class="basic-table-row ranking-row">
                <span>{{ item.rank }}</span>
                <span>{{ item.cityName }}</span>
                <span>{{ item.regionName }}</span>
                <span>{{ formatCurrency(item.revenue) }}</span>
                <span>{{ formatInteger(item.customerFlow) }}</span>
                <span>{{ formatInteger(item.storeCount) }}</span>
              </div>
            </div>
          </section>
        </template>
        <template v-else>
          <section class="info-grid">
            <article v-for="item in currentHighlights" :key="item.label" class="info-card">
              <span>{{ item.label }}</span>
              <strong>{{ item.value }}</strong>
              <p>{{ item.hint }}</p>
            </article>
          </section>

          <section class="page-grid">
            <DashboardChart :option="currentChartOption" :title="currentChartTitle" :subtitle="currentChartSubtitle" />
            <section class="panel-card">
              <div class="panel-header">
                <div>
                  <h2>{{ currentPanelTitle }}</h2>
                  <p>{{ currentPanelSubtitle }}</p>
                </div>
              </div>

              <div v-if="activePage === 'userManagement'" class="basic-table">
                <div class="basic-table-row basic-table-head">
                  <span>姓名</span>
                  <span>角色</span>
                  <span>状态</span>
                  <span>权限范围</span>
                </div>
                <div v-for="item in demoUsers" :key="item.name" class="basic-table-row">
                  <span>{{ item.name }}</span>
                  <span>{{ item.role }}</span>
                  <span>{{ item.status }}</span>
                  <span>{{ item.scope }}</span>
                </div>
              </div>

              <div v-else-if="activePage === 'storeManagement'" class="note-list">
                <div class="note-item">区域：{{ activeFilterText.region }}</div>
                <div class="note-item">城市：{{ activeFilterText.city }}</div>
                <div class="note-item">门店类型：{{ activeFilterText.storeType }}</div>
                <div class="note-item">月份：{{ activeFilterText.month }}</div>
              </div>

              <div v-else-if="activePage === 'profile'" class="note-list">
                <div class="note-item">登录账号：{{ sessionUser.username }}</div>
                <div class="note-item">角色名称：{{ sessionUser.roleName }}</div>
                <div class="note-item">当前日期：{{ currentDateLabel }}</div>
                <div class="note-item">当前数据源：本地样例聚合数据</div>
              </div>

              <div v-else-if="activePage === 'national'" class="compact-list">
                <div v-for="item in regionPerformance" :key="item.name" class="compact-row">
                  <span>{{ item.name }}</span>
                  <strong>{{ formatCurrency(item.total) }} 万元</strong>
                </div>
              </div>

              <div v-else class="note-list">
                <div v-for="item in currentNotes" :key="item" class="note-item">{{ item }}</div>
              </div>
            </section>
          </section>
        </template>
      </main>
    </div>

    <div v-if="mobileMenuOpen" class="sidebar-mask" @click="mobileMenuOpen = false"></div>
    <div v-if="loading" class="floating-message loading-message">正在加载分析结果...</div>
    <div v-if="errorMessage" class="floating-message error-message">{{ errorMessage }}</div>
  </section>
</template>

<script setup>
import { computed, onMounted, reactive, ref } from 'vue';

import { fetchDashboard, fetchFilters, loginWithPassword } from './api/dashboard';
import DashboardChart from './components/DashboardChart.vue';
import FilterPanel from './components/FilterPanel.vue';
import SummaryCard from './components/SummaryCard.vue';


const STORAGE_KEY = 'store-dashboard-session';
const currentDateLabel = new Intl.DateTimeFormat('zh-CN', {
  year: 'numeric',
  month: '2-digit',
  day: '2-digit',
}).format(new Date());

const defaultFilters = {
  region: '',
  city: '',
  storeType: '',
  month: '',
};

const navigationItems = [
  { key: 'home', label: '系统首页', subtitle: '查看总览指标与模块入口', description: '用于展示系统总览、关键指标和各分析模块入口。', category: 'Overview', icon: 'HM' },
  { key: 'profile', label: '我的信息', subtitle: '查看当前登录用户信息', description: '用于展示当前登录账号、角色与使用说明。', category: 'Account', icon: 'ME' },
  { key: 'userManagement', label: '用户管理', subtitle: '演示用户与权限结构', description: '预留用户列表、角色权限、账号状态等管理界面。', category: 'Management', icon: 'UM' },
  { key: 'storeManagement', label: '门店管理', subtitle: '展示门店与筛选范围', description: '适合承接门店列表、筛选条件、区域热力分布等内容。', category: 'Management', icon: 'SM' },
  { key: 'visualization', label: '可视化大屏', subtitle: '原有图表大屏页面', description: '聚合展示热力图、散点图、趋势图和排行表。', category: 'Analytics', icon: 'VD' },
  { key: 'competition', label: '核心市场竞争力分析', subtitle: '聚焦竞争格局与表现对比', description: '可用于区域、城市、门店类型的竞争力对比分析。', category: 'Analytics', icon: 'MC' },
  { key: 'value', label: '门店选址价值分析', subtitle: '聚焦选址潜力与回报', description: '适合承接选址推荐、价值热力、候选区域判断。', category: 'Analytics', icon: 'SV' },
  { key: 'national', label: '全国宏观战略分析', subtitle: '宏观区域趋势判断', description: '可用于全国层面的区域布局和时间趋势分析。', category: 'Analytics', icon: 'NS' },
  { key: 'operations', label: '店铺运营特征分析', subtitle: '聚焦运营结构与客流', description: '适合补充门店经营结构、客流特征和服务质量分析。', category: 'Analytics', icon: 'OP' },
];

const sidebarGroups = [
  { key: 'account', label: '我的信息', icon: 'ME', children: [{ pageKey: 'profile', label: '个人资料' }] },
  { key: 'users', label: '用户管理', icon: 'UM', children: [{ pageKey: 'userManagement', label: '用户列表' }] },
  { key: 'stores', label: '门店管理', icon: 'SM', children: [{ pageKey: 'storeManagement', label: '门店总览' }] },
  { key: 'screen', label: '可视化大屏', icon: 'VD', children: [{ pageKey: 'visualization', label: '经营大屏' }] },
  { key: 'competitionGroup', label: '核心市场竞争力分析', icon: 'MC', children: [{ pageKey: 'competition', label: '竞争力分析' }] },
  { key: 'valueGroup', label: '门店选址价值分析', icon: 'SV', children: [{ pageKey: 'value', label: '选址价值分析' }] },
  { key: 'nationalGroup', label: '全国宏观战略分析', icon: 'NS', children: [{ pageKey: 'national', label: '宏观战略分析' }] },
  { key: 'operationsGroup', label: '店铺运营特征分析', icon: 'OP', children: [{ pageKey: 'operations', label: '运营特征分析' }] },
];

const demoUsers = [
  { name: '系统管理员', role: '管理员', status: '启用', scope: '全部功能模块' },
  { name: '区域分析员', role: '分析员', status: '启用', scope: '可视化与竞争力分析' },
  { name: '运营专员', role: '运营人员', status: '待接入', scope: '运营特征分析' },
];

const loginForm = reactive({
  username: 'admin',
  password: 'Admin@123456',
});

const filterOptions = reactive({
  regions: [],
  cities: [],
  storeTypes: [],
  months: [],
});

const filters = ref({ ...defaultFilters });
const loading = ref(false);
const authLoading = ref(false);
const errorMessage = ref('');
const authErrorMessage = ref('');
const isAuthenticated = ref(false);
const dashboardInitialized = ref(false);
const activePage = ref('home');
const mobileMenuOpen = ref(false);
const expandedGroupKeys = ref([]);
const sessionUser = reactive({
  username: '',
  displayName: '',
  roleName: '',
  avatarText: 'AD',
});
const dashboard = reactive({
  summary: { totalStores: 0, totalRevenue: 0, totalCustomerFlow: 0, averageSatisfaction: 0 },
  heatmap: { xAxis: [], yAxis: [], values: [] },
  scatter: [],
  stackedBar: { categories: [], series: [] },
  trend: { categories: [], series: [] },
  ranking: [],
  recordCount: 0,
});

const currentPage = computed(() => navigationItems.find((item) => item.key === activePage.value) || navigationItems[0]);
const homeModules = computed(() => navigationItems.filter((item) => item.key !== 'home'));
const topCity = computed(() => dashboard.ranking[0] || null);
const regionPerformance = computed(() => {
  return dashboard.trend.series
    .map((item) => ({ name: item.name, total: item.data.reduce((sum, value) => sum + Number(value || 0), 0) }))
    .sort((left, right) => right.total - left.total);
});
const strongestRegion = computed(() => regionPerformance.value[0] || null);
const storeTypePerformance = computed(() => {
  return dashboard.heatmap.xAxis
    .map((name, index) => ({
      name,
      total: dashboard.heatmap.values
        .filter((item) => Number(item[0]) === index)
        .reduce((sum, item) => sum + Number(item[2] || 0), 0),
    }))
    .sort((left, right) => right.total - left.total);
});
const bestStoreType = computed(() => storeTypePerformance.value[0] || null);
const averageRevenuePerStore = computed(() => {
  if (!dashboard.summary.totalStores) {
    return 0;
  }
  return dashboard.summary.totalRevenue / dashboard.summary.totalStores;
});
const activeFilterText = computed(() => ({
  region: resolveOptionLabel(filterOptions.regions, filters.value.region, '全部区域'),
  city: resolveOptionLabel(filterOptions.cities, filters.value.city, '全部城市'),
  storeType: resolveOptionLabel(filterOptions.storeTypes, filters.value.storeType, '全部类型'),
  month: resolveOptionLabel(filterOptions.months, filters.value.month, '全部月份'),
}));

const currentHighlights = computed(() => {
  switch (activePage.value) {
    case 'profile':
      return [
        { label: '登录账号', value: sessionUser.username || '--', hint: '当前会话账户' },
        { label: '角色名称', value: sessionUser.roleName || '--', hint: '当前登录角色' },
        { label: '当前日期', value: currentDateLabel, hint: '本地页面展示日期' },
        { label: '数据状态', value: '样例数据', hint: '等待真实训练结果接入' },
      ];
    case 'userManagement':
      return [
        { label: '演示用户数', value: '3', hint: '预留用户、角色、状态结构' },
        { label: '当前角色', value: sessionUser.roleName || '--', hint: '当前登录态' },
        { label: '已启用模块', value: String(homeModules.value.length), hint: '侧边栏可见模块数' },
      ];
    case 'storeManagement':
      return [
        { label: '门店总量', value: formatInteger(dashboard.summary.totalStores), hint: '可作为门店管理首页指标' },
        { label: '覆盖城市', value: String(filterOptions.cities.length), hint: '当前样例数据中的城市数' },
        { label: '门店类型', value: String(filterOptions.storeTypes.length), hint: '当前样例数据中的门店类型数' },
      ];
    case 'competition':
      return [
        { label: '头部城市', value: topCity.value ? topCity.value.cityName : '--', hint: '营收表现最强城市' },
        { label: '领先区域', value: strongestRegion.value ? strongestRegion.value.name : '--', hint: '累计营收最高区域' },
        { label: '强势业态', value: bestStoreType.value ? bestStoreType.value.name : '--', hint: '平均热度最高门店类型' },
      ];
    case 'value':
      return [
        { label: '潜力区域', value: strongestRegion.value ? strongestRegion.value.name : '--', hint: '可作为优先选址区域' },
        { label: '样板城市', value: topCity.value ? topCity.value.cityName : '--', hint: '可参考扩张样板' },
        { label: '单店营收', value: `${formatCurrency(averageRevenuePerStore.value)} 万元`, hint: '总营收 / 门店数' },
      ];
    case 'national':
      return [
        { label: '区域数量', value: String(filterOptions.regions.length), hint: '宏观层面的区域覆盖范围' },
        { label: '月份跨度', value: String(filterOptions.months.length), hint: '趋势分析所覆盖月份数' },
        { label: '总营收', value: `${formatCurrency(dashboard.summary.totalRevenue)} 万元`, hint: '宏观经营量级' },
      ];
    case 'operations':
      return [
        { label: '总体客流', value: formatInteger(dashboard.summary.totalCustomerFlow), hint: '运营分析中的核心指标' },
        { label: '门店总量', value: formatInteger(dashboard.summary.totalStores), hint: '体现运营规模' },
        { label: '满意度', value: `${dashboard.summary.averageSatisfaction || 0}%`, hint: '服务质量整体表现' },
      ];
    default:
      return [];
  }
});

const currentNotes = computed(() => {
  switch (activePage.value) {
    case 'competition':
      return [
        `${topCity.value ? topCity.value.cityName : '头部城市'}当前营收排名领先。`,
        `${strongestRegion.value ? strongestRegion.value.name : '重点区域'}整体表现较强，可作为重点市场。`,
        `${bestStoreType.value ? bestStoreType.value.name : '重点业态'}可作为重点竞争业态。`,
      ];
    case 'value':
      return [
        `${strongestRegion.value ? strongestRegion.value.name : '重点区域'}可优先纳入新店候选池。`,
        `${bestStoreType.value ? bestStoreType.value.name : '强势业态'}更适合优先布局高潜力商圈。`,
        `${topCity.value ? topCity.value.cityName : '样板城市'}可作为选址样板进行复制。`,
      ];
    case 'operations':
      return [
        '客流、营收、门店结构已经可以承接更细的运营画像分析。',
        '后续可以继续接坪效、复购率、客单价等指标。',
        '当前页面适合展示店铺运营特征分析模块的整体框架。',
      ];
    default:
      return [];
  }
});

const currentChartTitle = computed(() => {
  if (activePage.value === 'competition') return '城市竞争力散点图';
  if (activePage.value === 'value') return '选址价值热力分析';
  if (activePage.value === 'national') return '区域战略趋势图';
  if (activePage.value === 'operations') return '门店运营结构图';
  if (activePage.value === 'storeManagement') return '门店热力分布';
  if (activePage.value === 'userManagement') return '门店结构概览';
  return '用户信息关联趋势图';
});

const currentChartSubtitle = computed(() => {
  if (activePage.value === 'competition') return '适合分析客流、营收、门店规模之间的关系。';
  if (activePage.value === 'value') return '按区域与门店类型观察选址价值热度。';
  if (activePage.value === 'national') return '观察不同区域在时间维度上的变化。';
  if (activePage.value === 'operations') return '展示各区域门店类型结构，便于观察运营分布。';
  if (activePage.value === 'storeManagement') return '适合作为门店管理页的总体分布图。';
  if (activePage.value === 'userManagement') return '用于辅助展示后台管理视图。';
  return '当前账号进入系统后可访问各分析模块。';
});

const currentPanelTitle = computed(() => {
  if (activePage.value === 'userManagement') return '用户列表示例';
  if (activePage.value === 'storeManagement') return '当前筛选范围';
  if (activePage.value === 'profile') return '账号信息';
  if (activePage.value === 'national') return '区域累计营收';
  return '分析结论';
});

const currentPanelSubtitle = computed(() => {
  if (activePage.value === 'userManagement') return '当前先展示静态结构，后续可接数据库。';
  if (activePage.value === 'storeManagement') return '后续可在这里展示门店列表与查询条件。';
  if (activePage.value === 'profile') return '当前版本先提供演示登录能力。';
  if (activePage.value === 'national') return '适合放在宏观战略分析页面右侧。';
  return '当前为界面演示文案，后续可替换为模型或规则输出。';
});

const currentChartOption = computed(() => {
  if (activePage.value === 'competition') return scatterOption.value;
  if (activePage.value === 'value' || activePage.value === 'storeManagement') return heatmapOption.value;
  if (activePage.value === 'operations' || activePage.value === 'userManagement') return stackedBarOption.value;
  return trendOption.value;
});

const heatmapOption = computed(() => buildHeatmapOption());
const scatterOption = computed(() => buildScatterOption());
const stackedBarOption = computed(() => buildStackedBarOption());
const trendOption = computed(() => buildTrendOption());

function resolveOptionLabel(options, value, fallback) {
  if (!value) return fallback;
  const target = options.find((item) => item.value === value);
  return target ? target.label : fallback;
}

function formatInteger(value) {
  return new Intl.NumberFormat('zh-CN', { maximumFractionDigits: 0 }).format(value || 0);
}

function formatCurrency(value) {
  return new Intl.NumberFormat('zh-CN', { minimumFractionDigits: 0, maximumFractionDigits: 2 }).format(value || 0);
}

function setSessionUser(user) {
  sessionUser.username = user.username || '';
  sessionUser.displayName = user.displayName || '系统管理员';
  sessionUser.roleName = user.roleName || '数据分析管理员';
  sessionUser.avatarText = user.avatarText || 'AD';
}

function saveSession(user) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(user));
}

function clearSession() {
  localStorage.removeItem(STORAGE_KEY);
  isAuthenticated.value = false;
  dashboardInitialized.value = false;
  activePage.value = 'home';
  mobileMenuOpen.value = false;
  authErrorMessage.value = '';
}

function restoreSession() {
  const raw = localStorage.getItem(STORAGE_KEY);
  if (!raw) return false;
  try {
    const user = JSON.parse(raw);
    setSessionUser(user);
    isAuthenticated.value = true;
    return true;
  } catch {
    localStorage.removeItem(STORAGE_KEY);
    return false;
  }
}

function applyDashboardPayload(payload) {
  dashboard.summary = payload.summary;
  dashboard.heatmap = payload.heatmap;
  dashboard.scatter = payload.scatter;
  dashboard.stackedBar = payload.stackedBar;
  dashboard.trend = payload.trend;
  dashboard.ranking = payload.ranking;
  dashboard.recordCount = payload.recordCount;
}

async function loadFilterOptions() {
  const payload = await fetchFilters();
  filterOptions.regions = payload.regions;
  filterOptions.cities = payload.cities;
  filterOptions.storeTypes = payload.storeTypes;
  filterOptions.months = payload.months;
}

async function initializeDashboard(force = false) {
  if (dashboardInitialized.value && !force) return;
  loading.value = true;
  errorMessage.value = '';
  try {
    await loadFilterOptions();
    const payload = await fetchDashboard(filters.value);
    applyDashboardPayload(payload);
    dashboardInitialized.value = true;
  } catch (error) {
    errorMessage.value = `初始化失败：${error.message}`;
  } finally {
    loading.value = false;
  }
}

async function loadDashboard() {
  loading.value = true;
  errorMessage.value = '';
  try {
    const payload = await fetchDashboard(filters.value);
    applyDashboardPayload(payload);
  } catch (error) {
    errorMessage.value = `数据加载失败：${error.message}`;
  } finally {
    loading.value = false;
  }
}

async function resetFilters() {
  filters.value = { ...defaultFilters };
  await loadDashboard();
}

async function handleLogin() {
  authLoading.value = true;
  authErrorMessage.value = '';
  try {
    const payload = await loginWithPassword({
      username: loginForm.username.trim(),
      password: loginForm.password,
    });
    setSessionUser(payload.user);
    saveSession(payload.user);
    isAuthenticated.value = true;
    activePage.value = 'home';
    await initializeDashboard(true);
  } catch (error) {
    authErrorMessage.value = error.message;
  } finally {
    authLoading.value = false;
  }
}

function handleLogout() {
  clearSession();
}

function getGroupKeyByPage(pageKey) {
  const targetGroup = sidebarGroups.find((group) => {
    return group.children.some((child) => child.pageKey === pageKey);
  });
  return targetGroup ? targetGroup.key : '';
}

function isGroupExpanded(groupKey) {
  return expandedGroupKeys.value.includes(groupKey);
}

function groupHasActivePage(group) {
  return group.children.some((child) => child.pageKey === activePage.value);
}

function toggleGroup(groupKey) {
  if (isGroupExpanded(groupKey)) {
    expandedGroupKeys.value = expandedGroupKeys.value.filter((item) => item !== groupKey);
    return;
  }
  expandedGroupKeys.value = [...expandedGroupKeys.value, groupKey];
}

function ensureGroupExpanded(pageKey) {
  const groupKey = getGroupKeyByPage(pageKey);
  if (groupKey && !isGroupExpanded(groupKey)) {
    expandedGroupKeys.value = [...expandedGroupKeys.value, groupKey];
  }
}

function selectPage(key) {
  activePage.value = key;
  ensureGroupExpanded(key);
  mobileMenuOpen.value = false;
}

function buildHeatmapOption() {
  return {
    tooltip: {
      position: 'top',
      formatter(params) {
        return `${dashboard.heatmap.yAxis[params.data[1]]}<br/>${dashboard.heatmap.xAxis[params.data[0]]}: ${params.data[2]} 万元`;
      },
    },
    grid: { left: 72, right: 28, top: 24, bottom: 50 },
    xAxis: { type: 'category', data: dashboard.heatmap.xAxis },
    yAxis: { type: 'category', data: dashboard.heatmap.yAxis },
    visualMap: {
      min: 0,
      max: Math.max(100, ...dashboard.heatmap.values.map((item) => Number(item[2]) || 0)),
      calculable: true,
      orient: 'horizontal',
      left: 'center',
      bottom: 0,
      inRange: { color: ['#dce9ff', '#7aa9ff', '#2347d1'] },
    },
    series: [{ type: 'heatmap', data: dashboard.heatmap.values, label: { show: true, color: '#102033' } }],
  };
}

function buildScatterOption() {
  return {
    color: ['#4f6bed', '#22a699', '#f39c4a'],
    tooltip: {
      formatter(params) {
        const [customerFlow, revenue, storeCount, satisfaction] = params.data.value;
        return [`${params.data.name} (${params.data.region})`, `客流量: ${formatInteger(customerFlow)}`, `营业额: ${formatCurrency(revenue)} 万元`, `门店数: ${formatInteger(storeCount)}`, `满意度: ${satisfaction}%`].join('<br/>');
      },
    },
    grid: { left: 62, right: 24, top: 24, bottom: 54 },
    xAxis: { name: '客流量', type: 'value' },
    yAxis: { name: '营业额(万元)', type: 'value' },
    series: [{ type: 'scatter', data: dashboard.scatter, symbolSize(data) { return Math.max(18, Math.min(58, Number(data[2]) / 3)); }, label: { show: true, formatter(params) { return params.data.name; }, position: 'top' } }],
  };
}

function buildStackedBarOption() {
  return {
    color: ['#4f6bed', '#22a699', '#f39c4a'],
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' } },
    legend: { top: 0 },
    grid: { left: 56, right: 24, top: 44, bottom: 36 },
    xAxis: { type: 'category', data: dashboard.stackedBar.categories },
    yAxis: { type: 'value', name: '门店数' },
    series: dashboard.stackedBar.series.map((item) => ({ ...item, type: 'bar', stack: 'stores', barMaxWidth: 40 })),
  };
}

function buildTrendOption() {
  return {
    color: ['#4f6bed', '#22a699', '#f39c4a'],
    tooltip: { trigger: 'axis' },
    legend: { top: 0 },
    grid: { left: 56, right: 24, top: 44, bottom: 36 },
    xAxis: { type: 'category', data: dashboard.trend.categories },
    yAxis: { type: 'value', name: '营业额(万元)' },
    series: dashboard.trend.series.map((item) => ({ ...item, type: 'line', smooth: true, symbolSize: 8, lineStyle: { width: 3 }, areaStyle: { opacity: 0.08 } })),
  };
}

onMounted(async () => {
  if (restoreSession()) {
    await initializeDashboard();
  }
});
</script>

<style scoped>
.auth-shell {
  display: grid;
  grid-template-columns: 1.15fr 0.85fr;
  min-height: 100vh;
  background: linear-gradient(180deg, #eef3fb 0%, #e7eef7 100%);
}

.auth-hero,
.login-panel {
  padding: 56px;
}

.eyebrow {
  margin: 0 0 12px;
  font-size: 12px;
  font-weight: 800;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: #3f60df;
}

.auth-hero {
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.auth-hero h1,
.login-panel h2,
.page-heading h1,
.panel-header h2 {
  margin: 0;
  color: #102033;
}

.auth-hero h1 {
  font-size: clamp(38px, 6vw, 60px);
  line-height: 1.05;
}

.auth-copy,
.login-copy,
.page-heading span,
.feature-card p,
.module-card p,
.info-card p,
.note-item,
.compact-row,
.login-hint {
  color: #637588;
}

.auth-copy,
.login-copy {
  font-size: 17px;
  line-height: 1.7;
}

.feature-list,
.compact-list,
.note-list,
.basic-table {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.feature-card,
.module-card,
.info-card,
.panel-card,
.login-panel {
  border: 1px solid rgba(16, 32, 51, 0.08);
  box-shadow: 0 18px 40px rgba(16, 32, 51, 0.08);
}

.feature-card,
.login-panel,
.module-card,
.info-card,
.panel-card {
  border-radius: 24px;
  background: rgba(255, 255, 255, 0.9);
}

.feature-card,
.module-card,
.info-card,
.panel-card {
  padding: 22px;
}

.login-panel {
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 16px;
  margin: 28px;
}

.login-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.field-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.field-group span {
  font-size: 14px;
  font-weight: 700;
  color: #43556b;
}

.field-group input {
  min-height: 46px;
  padding: 0 14px;
  border: 1px solid rgba(16, 32, 51, 0.12);
  border-radius: 14px;
  background: #f7f9fc;
}

.primary-button,
.ghost-button {
  min-height: 44px;
  padding: 0 16px;
  border: none;
  border-radius: 14px;
  cursor: pointer;
  font: inherit;
}

.primary-button {
  color: #ffffff;
  background: linear-gradient(135deg, #2347d1 0%, #22a699 100%);
}

.ghost-button {
  color: #2347d1;
  background: rgba(79, 107, 237, 0.1);
}

.error-text {
  margin: 0;
  color: #c13c37;
}

.app-shell {
  display: flex;
  min-height: 100vh;
  background: linear-gradient(180deg, #eff3f9 0%, #e7edf6 100%);
}

.sidebar {
  position: sticky;
  top: 0;
  display: flex;
  flex-direction: column;
  width: 286px;
  min-width: 286px;
  height: 100vh;
  padding: 24px 16px 20px;
  background: linear-gradient(180deg, #161d33 0%, #1d2544 100%);
  z-index: 20;
}

.sidebar-profile {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  padding-bottom: 22px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  color: #ffffff;
}

.avatar-circle {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 68px;
  height: 68px;
  border-radius: 50%;
  background: linear-gradient(135deg, #4f6bed 0%, #22a699 100%);
  font-weight: 800;
  color: #ffffff;
}

.sidebar-profile span {
  color: rgba(255, 255, 255, 0.66);
}

.menu-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
  flex: 1;
  padding-top: 18px;
  overflow-y: auto;
}

.menu-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.menu-item,
.menu-group-trigger {
  display: flex;
  align-items: center;
  gap: 12px;
  width: 100%;
  padding: 12px 10px;
  border: none;
  border-radius: 14px;
  background: transparent;
  color: rgba(255, 255, 255, 0.9);
  text-align: left;
  cursor: pointer;
}

.menu-item-active,
.menu-group-active .menu-group-trigger {
  background: rgba(79, 107, 237, 0.18);
}

.menu-group-open .menu-group-trigger {
  background: rgba(255, 255, 255, 0.05);
}

.menu-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 38px;
  height: 38px;
  border-radius: 11px;
  background: rgba(79, 107, 237, 0.12);
  color: #2347d1;
  font-size: 12px;
  font-weight: 800;
}

.menu-item .menu-icon,
.menu-group-trigger .menu-icon {
  background: rgba(255, 255, 255, 0.08);
  color: #ffffff;
}

.menu-text,
.menu-label {
  display: flex;
  align-items: center;
  min-width: 0;
  font-size: 14px;
  font-weight: 700;
}

.menu-arrow {
  margin-left: auto;
  font-size: 12px;
  color: rgba(255, 255, 255, 0.58);
}

.submenu-list {
  display: flex;
  flex-direction: column;
  gap: 6px;
  padding-left: 50px;
}

.submenu-item {
  min-height: 38px;
  padding: 0 12px;
  border: none;
  border-radius: 12px;
  background: transparent;
  color: rgba(255, 255, 255, 0.72);
  text-align: left;
  cursor: pointer;
}

.submenu-item-active {
  color: #ffffff;
  background: rgba(79, 107, 237, 0.32);
  box-shadow: inset 3px 0 0 #7ea1ff;
}

.sidebar-logout {
  color: #ffffff;
  background: rgba(255, 255, 255, 0.12);
}

.workspace-shell {
  flex: 1;
  min-width: 0;
}

.topbar {
  display: flex;
  justify-content: space-between;
  gap: 18px;
  align-items: center;
  padding: 24px 28px 0;
}

.menu-toggle {
  display: none;
}

.page-heading p,
.topbar-meta span {
  margin: 0;
  font-size: 12px;
  font-weight: 800;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: #4f6bed;
}

.page-heading h1 {
  margin-top: 8px;
  font-size: clamp(28px, 4vw, 42px);
}

.page-heading span {
  display: block;
  margin-top: 8px;
  font-size: 15px;
}

.topbar-meta {
  display: flex;
  flex-direction: column;
  align-items: end;
  gap: 10px;
  color: #102033;
}

.workspace-content {
  display: flex;
  flex-direction: column;
  gap: 20px;
  padding: 24px 28px 40px;
}

.summary-grid,
.module-grid,
.info-grid,
.page-grid,
.chart-grid {
  display: grid;
  gap: 18px;
}

.summary-grid,
.info-grid {
  grid-template-columns: repeat(4, minmax(0, 1fr));
}

.module-grid {
  grid-template-columns: repeat(3, minmax(0, 1fr));
}

.page-grid,
.chart-grid {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}

.module-top {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 12px;
}

.info-card {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.info-card span {
  font-size: 13px;
  font-weight: 700;
  color: #556a80;
}

.info-card strong {
  font-size: 28px;
  color: #102033;
}

.panel-header {
  display: flex;
  justify-content: space-between;
  gap: 16px;
  align-items: center;
  margin-bottom: 16px;
}

.panel-header p {
  margin: 6px 0 0;
  color: #637588;
}

.compact-row,
.note-item,
.basic-table-row {
  padding: 14px 16px;
  border-radius: 16px;
  background: #f7f9fc;
}

.compact-row {
  display: grid;
  grid-template-columns: 1fr auto;
}

.basic-table-row {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 12px;
}

.basic-table-head {
  font-weight: 700;
  color: #43556b;
  background: transparent;
}

.ranking-row {
  grid-template-columns: 0.7fr 1fr 1fr 1.2fr 1.2fr 0.8fr;
}

.wide-card {
  grid-column: span 2;
}

.sidebar-mask {
  display: none;
}

.floating-message {
  position: fixed;
  right: 24px;
  bottom: 24px;
  z-index: 40;
  padding: 12px 16px;
  border-radius: 14px;
  color: #ffffff;
  box-shadow: 0 12px 28px rgba(16, 32, 51, 0.14);
}

.loading-message {
  background: rgba(16, 32, 51, 0.92);
}

.error-message {
  background: #c13c37;
}

@media (max-width: 1200px) {
  .summary-grid,
  .info-grid,
  .module-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 980px) {
  .auth-shell,
  .page-grid,
  .chart-grid {
    grid-template-columns: 1fr;
  }

  .wide-card {
    grid-column: span 1;
  }
}

@media (max-width: 900px) {
  .sidebar {
    position: fixed;
    left: -100%;
    transition: left 180ms ease;
  }

  .sidebar-open {
    left: 0;
  }

  .sidebar-mask {
    display: block;
    position: fixed;
    inset: 0;
    background: rgba(16, 32, 51, 0.42);
    z-index: 10;
  }

  .menu-toggle {
    display: inline-flex;
    align-items: center;
    justify-content: center;
  }

  .topbar {
    align-items: start;
    flex-wrap: wrap;
  }

  .topbar-meta {
    align-items: start;
  }
}

@media (max-width: 760px) {
  .auth-hero,
  .login-panel,
  .workspace-content,
  .topbar {
    padding-left: 16px;
    padding-right: 16px;
  }

  .login-panel {
    margin: 16px;
    padding-top: 28px;
    padding-bottom: 28px;
  }

  .summary-grid,
  .module-grid,
  .info-grid,
  .basic-table-row,
  .ranking-row {
    grid-template-columns: 1fr;
  }

  .basic-table-head {
    display: none;
  }
}
</style>
