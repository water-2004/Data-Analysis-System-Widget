# 门店数据可视化分析系统

基于 `Django + Vue 3 + ECharts` 的前后端分离示例，聚焦论文需求中的可视化展示与前后端交互能力。

## 功能范围

- 按区域、城市、门店类型、月份筛选分析结果
- 展示核心指标卡片
- 展示热力图、散点图、堆叠柱状图、时间趋势折线图
- 通过后端 API 返回聚合分析结果，便于后续替换为 Spark 产出

## 目录结构

```text
backend/   Django API
frontend/  Vue 3 + ECharts
docs/      项目说明与接口文档
```

## 如何查看当前前端界面

1. 打开一个终端，启动后端：

```bash
python backend/manage.py runserver
```

2. 再打开一个终端，启动前端：

```bash
cd frontend
npm run dev
```

3. 浏览器访问：

```text
http://127.0.0.1:5173
```

登录页演示账号：

```text
用户名：admin
密码：Admin@123456
```

当前页面使用的是后端内置样例数据，所以即使你同学那边的真实训练数据还没准备好，你也可以先完整查看登录页、侧边栏、图表页和接口联调效果。

## 后端启动

当前仓库已经包含一份本地依赖目录 `backend/.vendor`，可以直接运行：

```bash
python backend/manage.py runserver
```

默认地址：`http://127.0.0.1:8000`

如果你想重新安装依赖，也可以用下面的方式：

```bash
cd backend
python -m pip install --target .vendor -r requirements.txt
python manage.py runserver
```

## 前端启动

如果依赖已经安装过，直接执行：

```bash
cd frontend
npm run dev
```

如果本地还没装依赖，先执行：

```bash
cd frontend
npm install
npm run dev
```

默认地址：`http://127.0.0.1:5173`

如需修改接口地址，可设置环境变量：

```bash
VITE_API_BASE_URL=http://127.0.0.1:8000
```

## 快速验证

- 后端筛选接口：访问 `http://127.0.0.1:8000/api/filters/`
- 后端大屏接口：访问 `http://127.0.0.1:8000/api/dashboard/`
- 前端页面：访问 `http://127.0.0.1:5173`
- 页面联动验证：切换区域、城市、门店类型、月份后点击“条件查询”

## API

- `POST /api/auth/login/`：登录接口
- `GET /api/filters/`：获取筛选项
- `GET /api/dashboard/?region=north&city=hangzhou&storeType=supermarket&month=2025-03`

详细接口说明见 `docs/api.md`。

## 说明

当前后端使用内置样例数据和服务层聚合逻辑，便于先完成前后端交互。后续只需替换 `backend/analytics/services.py` 中的数据来源，即可对接 Spark、数据库或企业 API。
