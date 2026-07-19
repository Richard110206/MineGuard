<div align="center">

# 🛡️ MineGuard

**矿井安全监控平台 — 基于 YOLOv11 的实时安全行为识别与检测系统**

<img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Django-5.2-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django"> <img src="https://img.shields.io/badge/Vue-3.5-4FC08D?style=for-the-badge&logo=vuedotjs&logoColor=white" alt="Vue"> <img src="https://img.shields.io/badge/YOLOv11-8.4-2196F3?style=for-the-badge" alt="YOLOv11"> <img src="https://img.shields.io/badge/PyTorch-2.13-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch">

<img src="https://img.shields.io/badge/uv-0.11-A86BDA?style=for-the-badge" alt="uv"> <img src="https://img.shields.io/badge/Vite-8.0-646CFF?style=for-the-badge&logo=vite&logoColor=white" alt="Vite"> <img src="https://img.shields.io/badge/Pinia-3.0-FFC107?style=for-the-badge" alt="Pinia"> <img src="https://img.shields.io/badge/DRF-3.17-FF6C37?style=for-the-badge" alt="DRF"> <img src="https://img.shields.io/badge/SimpleJWT-5.5-E91E63?style=for-the-badge" alt="SimpleJWT"> <img src="https://img.shields.io/badge/Channels-4.3-00BCD4?style=for-the-badge" alt="Channels">

<img src="https://img.shields.io/badge/License-MIT-F5A623?style=for-the-badge" alt="License"> <img src="https://img.shields.io/badge/Platform-macOS_%7C_Linux-lightgrey?style=for-the-badge" alt="Platform">

**[English](README.md)**

*中国矿业大学 — 安全行为识别与智能检测课题*

</div>

---

## 📖 项目概述

MineGuard 是一套为**矿井环境**设计的实时安全监控平台。系统利用 **YOLOv11** 目标检测算法对监控摄像头采集的实时视频流进行分析，能够自动识别未佩戴安全帽、危险区域闯入、人员超限等违规行为。

前端采用受监控指挥中心启发的**暗色战术仪表盘**风格，通过 WebSocket 实现实时视频流推送，JWT 保障用户认证安全，模块化的服务架构支撑可扩展的检测能力。MineGuard 将前沿 AI 检测技术与实际工业安全管理需求相结合，为矿井安全生产保驾护航。

---

## ✨ 核心功能

### 🎯 实时目标检测
- 通过 **WebSocket** 进行实时视频流分析（base64 JPEG 帧传输）
- 可配置 YOLOv11 模型变体：`yolo11n / s / m / l / x` 及自定义 `.pt` 模型
- 可调节**置信度阈值**和**目标帧率**参数
- 线程安全的模型缓存与懒加载机制
- 摄像头断开后自动重连

### 🔐 用户认证系统
- 基于 **SimpleJWT** 的认证机制（Access Token + Refresh Token）
- 用户注册与密码加密存储
- Axios 请求拦截器自动附加 JWT Token
- 受保护的 API 端点，401 自动重定向登录页
- 跨页面刷新的会话持久化（localStorage）

### 📊 安全监控仪表盘
- 实时统计数据：**检测帧数、目标数、FPS、平均目标数/帧**
- **目标计数图表** — 按类别展示的水平柱状图
- **置信度分布图** — 检测置信度直方图
- **分类表格** — 可排序的检测结果（数量 + 百分比）
- 每次检测会话的运行时间追踪

### 📸 违规证据抓拍
- 一键截图（快捷键 **Space**）
- 截图附带检测元数据（JSON 格式）
- 可滚动的缩略图画廊，带时间戳
- 通过 Django ORM 持久化存储（SQLite3）

### ⚡ 技术亮点

| 层级 | 技术 | 说明 |
|------|------|------|
| 视频传输 | Django Channels | 基于 WebSocket 的 InMemoryChannelLayer |
| 帧渲染 | HTML5 Canvas | base64 JPEG 解码 + `drawImage` 渲染 |
| AI 推理 | Ultralytics YOLOv11 | 线程安全的单例模型缓存 |
| 并发控制 | Threading Locks | 流启动/停止的竞态条件保护 |
| WS 重连 | 指数退避策略 | 最大 10 次重试，上限 30 秒 |
| 摄像头重连 | OpenCV | 连续 30 帧失败后自动重连 |
| 认证链路 | SimpleJWT + Axios | 请求/响应拦截器管道 |

---

## 🛠️ 技术栈

### 后端

| 类别 | 技术 | 版本 |
|------|------|------|
| Web 框架 | Django | 5.2 |
| REST API | Django REST Framework | 3.17 |
| 认证 | SimpleJWT | 5.5 |
| WebSocket | Django Channels | 4.3 |
| ASGI 服务器 | Daphne | 4.2 |
| 计算机视觉 | OpenCV | 4.11 |
| AI 检测 | Ultralytics (YOLOv11) | 8.4 |
| 深度学习 | PyTorch | 2.13 |
| 包管理器 | uv | 0.11 |

### 前端

| 类别 | 技术 | 版本 |
|------|------|------|
| UI 框架 | Vue | 3.5 |
| 构建工具 | Vite | 8.0 |
| 状态管理 | Pinia | 3.0 |
| 路由 | Vue Router | 5.1 |
| HTTP 客户端 | Axios | 1.17 |
| 图表 | Chart.js + vue-chartjs | 4.5 |
| 标题字体 | Chakra Petch | — |
| 等宽字体 | JetBrains Mono | — |

---

## 🚀 快速开始

### 环境要求

- **Python** >= 3.12，已安装 [uv](https://docs.astral.sh/uv/)
- **Node.js** >= 18，已安装 npm

```bash
# 安装 uv（如尚未安装）
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 1. 克隆仓库

```bash
git clone https://github.com/Richard110206/MineGuard.git
cd MineGuard
```

### 2. 安装依赖

```bash
# 后端依赖
uv sync

# 前端依赖
cd frontend && npm install && cd ..
```

### 3. 数据库迁移

```bash
cd backend
uv run python manage.py migrate
```

### 4. 启动服务

```bash
# 终端 1 — 启动后端
make backend

# 终端 2 — 启动前端
make frontend
```

### 5. 访问平台

打开浏览器访问 **http://localhost:5173**，注册新账号后登录即可进入检测仪表盘。

---

## 📁 项目结构

```
MineGuard/
├── backend/                           # Django 后端
│   ├── accounts/                      # 认证 App（JWT 注册/登录）
│   ├── config/                        # 项目配置与设置
│   ├── detection/                     # 核心检测 App
│   │   ├── consumers.py               # WebSocket 流消费者
│   │   ├── models.py                  # 截图数据模型
│   │   ├── serializers.py             # API 序列化器
│   │   ├── services/
│   │   │   ├── stream_service.py      # 视频采集与广播
│   │   │   ├── yolo_service.py        # YOLO 模型加载与推理
│   │   │   └── statistics_service.py  # 实时统计累加器
│   │   ├── urls.py                    # REST API 端点
│   │   └── views.py                   # API 视图
│   ├── routing.py                     # WebSocket 路由
│   └── manage.py                      # Django 管理脚本
├── frontend/                          # Vue 3 前端单页应用
│   └── src/
│       ├── components/                # UI 组件
│       │   ├── layout/                #   顶部导航栏
│       │   ├── screenshots/           #   截图按钮、截图画廊
│       │   ├── statistics/            #   仪表盘、图表、数据表
│       │   └── stream/                #   视频画布、控制面板、状态指示
│       ├── composables/               # Canvas 渲染组合式函数
│       ├── router/                    # 路由配置 + 认证守卫
│       ├── services/                  # Axios API + WebSocket 客户端
│       ├── stores/                    # Pinia 状态管理（认证/流/统计/截图）
│       └── views/                     # 检测页面、登录页面
├── models/                            # 自定义 YOLO 模型文件 (.pt)
├── media/                             # 截图存储目录
├── pyproject.toml                     # Python 依赖配置 (uv)
├── Makefile                           # 开发快捷命令
└── .gitignore
```

---

## 🔌 接口文档

### 认证接口

| 方法 | 端点 | 认证 | 说明 |
|------|------|------|------|
| `POST` | `/api/auth/register/` | ❌ | 用户注册 |
| `POST` | `/api/auth/token/` | ❌ | 获取 JWT Token |
| `POST` | `/api/auth/token/refresh/` | ❌ | 刷新 Access Token |
| `GET` | `/api/auth/profile/` | ✅ | 获取当前用户信息 |

### 检测接口

| 方法 | 端点 | 认证 | 说明 |
|------|------|------|------|
| `GET` | `/api/models/` | ❌ | 获取可用模型列表 |
| `POST` | `/api/stream/start/` | ✅ | 启动检测视频流 |
| `POST` | `/api/stream/stop/` | ✅ | 停止检测视频流 |
| `GET` | `/api/statistics/` | ✅ | 获取实时统计数据 |
| `POST` | `/api/screenshot/` | ✅ | 抓拍当前画面截图 |
| `GET` | `/api/screenshots/` | ✅ | 获取截图列表 |

### WebSocket 接口

| 协议 | 端点 | 说明 |
|------|------|------|
| `WS` | `ws://host:8000/ws/stream/` | 实时推送标注帧 + 统计数据 |

---

## 📜 开源许可

本项目基于 **MIT 许可证** 开源。

---

<div align="center">

**用 ❤️ 构建 · MineGuard 团队**

*中国矿业大学*

**矿井安全 · 智能守护**

</div>
