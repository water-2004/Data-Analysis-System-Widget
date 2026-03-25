# 环境清单

## 1. 基础运行环境

当前项目已验证通过的本地开发环境如下：

| 项目 | 版本 |
| --- | --- |
| Python | 3.13.0 |
| Node.js | 22.14.0 |
| npm | 10.9.2 |
| PowerShell | Windows PowerShell |

## 2. 后端环境

### 2.1 直接依赖

`backend/requirements.txt` 当前只有一项直接依赖：

```text
Django==5.2.12
```

这是正常的，因为当前后端代码只直接使用 Django。

### 2.2 传递依赖

安装 Django 后，会自动安装以下依赖：

| 包名 | 版本 | 说明 |
| --- | --- | --- |
| Django | 5.2.12 | 后端主框架 |
| asgiref | 3.11.1 | Django ASGI 支持依赖 |
| sqlparse | 0.5.5 | Django SQL 解析依赖 |
| tzdata | 2025.3 | 时区数据依赖 |

### 2.3 后端安装方式

方式一：安装到本地 `.vendor` 目录

```bash
cd backend
python -m pip install --target .vendor -r requirements.txt
python manage.py migrate
python manage.py runserver
```

方式二：使用虚拟环境

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## 3. 前端环境

根据 `frontend/package-lock.json`，当前前端实际安装并验证过的版本如下：

| 包名 | 版本 | 说明 |
| --- | --- | --- |
| vue | 3.5.30 | 前端主框架 |
| vite | 6.4.1 | 构建工具 |
| @vitejs/plugin-vue | 5.2.4 | Vue 插件 |
| echarts | 5.6.0 | 图表库 |

前端安装与启动：

```bash
cd frontend
npm install
npm run dev
```

## 4. 默认访问地址

| 服务 | 地址 |
| --- | --- |
| 后端 | `http://127.0.0.1:8000` |
| 前端 | `http://127.0.0.1:5173` |

## 5. 演示账号

```text
用户名：admin
密码：Admin@123456
```

## 6. 说明

- 当前仓库不会提交 `backend/.vendor`、`.venv`、`node_modules`、`dist` 等本地依赖目录
- 因此 GitHub 上看到的仓库内容默认不包含安装后的依赖文件
- 如果后续需要更强复现性，可以继续补一份锁定型依赖文件，例如后端 `requirements-lock.txt`