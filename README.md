# 门店数据可视化分析系统

基于 `Django + Vue 3 + ECharts` 的前后端分离项目，面向门店经营分析场景，提供登录页、侧边栏后台框架、多分析模块页面和可视化大屏能力。

## 项目简介

本项目聚焦论文需求中的前后端部分实现，当前已完成：

- 登录界面与演示登录接口
- 后台管理风格左侧侧边栏
- 系统首页、我的信息、用户管理、门店管理等页面框架
- 可视化大屏页面与筛选联动
- 核心市场竞争力分析、门店选址价值分析、全国宏观战略分析、店铺运营特征分析等模块页面
- 后端统一数据接口与接口文档

当前后端使用样例聚合数据，方便前后端联调。后续接入真实训练结果时，只需替换服务层数据来源，不需要重写页面结构。

## 技术栈

| 层级 | 技术 |
| --- | --- |
| 前端 | Vue 3、Vite、ECharts |
| 后端 | Django 5 |
| 数据交互 | REST API、JSON |
| 代码规范 | `.editorconfig`、Google 风格 Python Docstring |

## 环境清单

当前项目已验证通过的开发环境如下：

| 分类 | 版本 |
| --- | --- |
| Python | 3.13.0 |
| Node.js | 22.14.0 |
| npm | 10.9.2 |
| Django | 5.2.12 |
| asgiref | 3.11.1 |
| sqlparse | 0.5.5 |
| tzdata | 2025.3 |
| Vue | 3.5.30 |
| Vite | 6.4.1 |
| `@vitejs/plugin-vue` | 5.2.4 |
| ECharts | 5.6.0 |

详细环境说明见 [docs/environment.md](docs/environment.md)。

## 系统结构图

```mermaid
flowchart LR
    A[登录页] --> B[系统首页]
    B --> C[可视化大屏]
    B --> D[用户管理]
    B --> E[门店管理]
    B --> F[核心市场竞争力分析]
    B --> G[门店选址价值分析]
    B --> H[全国宏观战略分析]
    B --> I[店铺运营特征分析]
    C --> J[筛选条件]
    J --> K[热力图]
    J --> L[散点图]
    J --> M[堆叠柱状图]
    J --> N[趋势折线图]
    J --> O[排行表]
```

## 功能模块

- `系统首页`：展示总览指标、模块入口和区域经营摘要
- `我的信息`：展示当前登录用户和当前系统状态
- `用户管理`：演示用户列表与权限结构
- `门店管理`：展示门店维度信息与筛选范围
- `可视化大屏`：展示多图表分析与查询联动
- `核心市场竞争力分析`：展示区域、城市与业态竞争力视角
- `门店选址价值分析`：展示选址热力与建议信息
- `全国宏观战略分析`：展示区域战略趋势与宏观指标
- `店铺运营特征分析`：展示门店结构、客流与运营洞察

## 仓库结构

```text
backend/   Django API
docs/      接口文档与环境清单
frontend/  Vue 前端页面
```

## 快速开始

### 1. 启动后端

仓库默认不提交 `backend/.vendor` 依赖目录，因此首次运行需要先安装后端依赖。

```bash
cd backend
python -m pip install --target .vendor -r requirements.txt
python manage.py migrate
python manage.py runserver
```

后端默认地址：

```text
http://127.0.0.1:8000
```

说明：

- `backend/requirements.txt` 目前只有一行，是因为后端直接依赖只有 `Django`
- `asgiref`、`sqlparse`、`tzdata` 属于 Django 的传递依赖，安装 Django 时会自动带上
- 如果你想看完整已验证版本，请看 [docs/environment.md](docs/environment.md)

如果你更习惯使用虚拟环境，也可以这样启动：

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### 2. 启动前端

```bash
cd frontend
npm install
npm run dev
```

前端默认地址：

```text
http://127.0.0.1:5173
```

### 3. 登录系统

演示账号如下：

```text
用户名：admin
密码：Admin@123456
```

## 运行说明

- 启动后端后，可访问 `http://127.0.0.1:8000/api/filters/` 验证接口是否正常
- 启动前端后，访问 `http://127.0.0.1:5173`
- 登录成功后，可通过左侧侧边栏切换各分析模块页面
- 在 `可视化大屏` 页面中，可按区域、城市、门店类型、月份进行查询

如需修改前端接口地址，可设置环境变量：

```bash
VITE_API_BASE_URL=http://127.0.0.1:8000
```

## 接口说明

当前已提供以下接口：

- `POST /api/auth/login/`：登录接口
- `GET /api/filters/`：获取筛选项
- `GET /api/dashboard/`：获取大屏分析数据

详细字段说明见 [docs/api.md](docs/api.md)。

## 当前状态

- 前端已完成登录页、后台侧边栏和主要分析页面框架
- 后端已完成登录接口、筛选接口和分析数据接口
- 前后端联调已通过
- 可以直接用于课程展示、论文截图和后续真实数据接入

## 后续接入真实数据

如果同学后续提供真实训练结果或 Spark 聚合结果，建议直接替换：

- `backend/analytics/services.py`

只要保持返回 JSON 结构一致，前端页面和接口调用方式无需修改。