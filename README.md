<div align="center">

# 🛡️ MineGuard

**Mine Safety Monitoring Platform**

矿井安全监控平台 — 基于 YOLOv11 的实时安全行为识别与检测系统

Real-time safety behavior recognition and detection system for underground mine surveillance

[![Python](https://img.shields.io/badge/Python-3.12-blue?style=flat-square&logo=python)](https://python.org)
[![Django](https://img.shields.io/badge/Django-5.2-green?style=flat-square&logo=django)](https://djangoproject.com)
[![Vue](https://img.shields.io/badge/Vue-3.5-4FC08D?style=flat-square&logo=vuedotjs)](https://vuejs.org)
[![YOLO](https://img.shields.io/badge/YOLOv11-8.4-2196F3?style=flat-square)](https://ultralytics.com)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-macOS%20%7C%20Linux-lightgrey?style=flat-square)]()

[![uv](https://img.shields.io/badge/uv-0.11-A86BDA?style=flat-square&logo=astral)](https://docs.astral.sh/uv/)
[![Vite](https://img.shields.io/badge/Vite-8.0-646CFF?style=flat-square&logo=vite)](https://vitejs.dev)
[![Pinia](https://img.shields.io/badge/Pinia-3.0-FFC107?style=flat-square)](https://pinia.vuejs.org)
[![DRF](https://img.shields.io/badge/DRF-3.17-FF6C37?style=flat-square)](https://www.django-rest-framework.org)
[![JWT](https://img.shields.io/badge/SimpleJWT-5.5-E91E63?style=flat-square)](https://django-rest-framework-simplejwt.readthedocs.io)
[![WebSocket](https://img.shields.io/badge/WebSocket-Channels-00BCD4?style=flat-square)](https://channels.readthedocs.io)

<br />

*A collaborative project by **China University of Mining and Technology***

中国矿业大学 — 安全行为识别与智能检测课题

</div>

---

## 📖 Overview / 项目概述

**English**

MineGuard is a real-time safety monitoring platform designed for underground mine environments. It leverages YOLOv11 object detection to analyze live video streams, identifying safety violations such as missing helmets, unauthorized zone entry, and overcrowding. The system features a dark-themed tactical dashboard inspired by surveillance command centers, providing administrators with an intuitive interface for continuous safety oversight.

**中文**

MineGuard 是一套为矿井环境设计的实时安全监控平台。系统利用 YOLOv11 目标检测算法分析实时视频流，能够识别未佩戴安全帽、危险区域闯入、人员超限等违规行为。前端采用受监控指挥中心启发的暗色战术仪表盘风格，为管理人员提供直观的连续安全监控界面。

---

## ✨ Features / 核心功能

### 🎯 Real-time Detection / 实时目标检测
- Live video stream analysis via **WebSocket** (base64 JPEG frames)
- 可配置目标检测模型：`yolo11n / s / m / l / x` 及自定义 `.pt` 模型
- Adjustable **confidence threshold** and **target FPS** settings
- Automatic stream reconnection on failure

### 🔐 Authentication / 用户认证系统
- **JWT-based** authentication (SimpleJWT)
- User registration and login with encrypted password storage
- Token auto-refresh and session persistence
- Protected API endpoints with role-based access control

### 📊 Safety Dashboard / 安全监控仪表盘
- Real-time detection statistics: **frames, objects, FPS, average objects/frame**
- **Object count chart** — bar chart visualization by class
- **Confidence distribution** — detection confidence histogram
- **Class table** — sortable detection results with counts and percentages

### 📸 Evidence Capture / 违规证据抓拍
- One-click screenshot capture (hotkey **Space**)
- Screenshots stored with detection metadata (JSON)
- Scrollable thumbnail gallery with timestamps

### ⚡ Tech Highlights / 技术亮点
| Feature | Implementation |
|---------|----------------|
| Video Streaming | Django Channels + InMemoryChannelLayer (WebSocket) |
| Frame Rendering | HTML5 Canvas with base64 JPEG decoding |
| AI Inference | Ultralytics YOLOv11 with thread-safe model caching |
| Concurrency Protection | Threading locks on stream service to prevent race conditions |
| Auto-reconnect | WebSocket exponential backoff (max 10 retries, 30s ceiling) |
| Camera Reconnect | OpenCV auto-reconnect after 30 consecutive frame failures |

---

## 🏗️ Architecture / 系统架构

```
┌───────────────────────────────────────────────────────────────────┐
│                        Frontend (Vue 3 + Vite)                     │
│  ┌─────────────┐  ┌──────────────┐  ┌──────────────────────────┐ │
│  │  LoginView   │  │ DetectionView│  │  StatsDashboard / Charts  │ │
│  └──────┬──────┘  └──────┬───────┘  └────────────┬─────────────┘ │
│         │                 │                        │               │
│  ┌──────┴─────────────────┴────────────────────────┴───────────┐ │
│  │  Pinia Stores  │  Axios API Client  │  WebSocket Client      │ │
│  │  (auth/stream/ │  (JWT interceptor) │  (auto-reconnect)       │ │
│  │  statistics/    │                   │                         │ │
│  │  screenshots)   │                   │                         │ │
│  └────────────────┬──────────────────┬────────────────────────┘ │
└───────────────────┼──────────────────┼───────────────────────────┘
                    │ HTTP (REST)      │ WebSocket (ws://)
                    ▼                  ▼
┌───────────────────────────────────────────────────────────────────┐
│                     Backend (Django 5.2 + Daphne ASGI)             │
│  ┌──────────────┐  ┌───────────────┐  ┌────────────────────────┐│
│  │  accounts app │  │  detection app │  │  Channels (WebSocket)   ││
│  │  JWT auth     │  │  REST API      │  │  StreamConsumer        ││
│  │  register/    │  │  stream ctrl   │  │  group_send("stream")  ││
│  │  profile      │  │  screenshots   │  │                        ││
│  └──────────────┘  └───────┬────────┘  └───────────┬────────────┘│
│                            │                       │             │
│  ┌─────────────────────────┴───────────────────────┴───────────┐│
│  │                    Service Layer (Singletons)                  ││
│  │  ┌────────────────┐  ┌─────────────────┐  ┌──────────────┐ ││
│  │  │  YOLOService   │  │  StreamService    │  │ StatsService │ ││
│  │  │  Model loading  │  │  VideoCapture     │  │ Counter-based│ ││
│  │  │  Inference      │  │  Capture loop     │  │ accumulators │ ││
│  │  │  Thread-safe    │  │  JPEG encode      │  │              │ ││
│  │  └────────────────┘  │  Thread-safe      │  └──────────────┘ ││
│  │                      └─────────────────┘                     ││
│  └───────────────────────────────┬──────────────────────────────┘│
│                                  │                                │
│  ┌───────────────────────────────┴──────────────────────────────┐│
│  │            SQLite3  ·  Media Storage  ·  Django Admin         ││
│  └──────────────────────────────────────────────────────────────┘│
└───────────────────────────────────────────────────────────────────┘
                     │
                     ▼
┌───────────────────────────────────────────────────────────────────┐
│                  Camera / Video Source (OpenCV)                    │
│         Webcam (index 0)  ·  RTSP stream  ·  Video file           │
└───────────────────────────────────────────────────────────────────┘
```

---

## 🛠️ Tech Stack / 技术栈

### Backend / 后端

| Category | Technology | Purpose |
|----------|-----------|---------|
| Web Framework | ![Django](https://img.shields.io/badge/Django-5.2-green?style=flat-square) | Core application framework |
| API | ![DRF](https://img.shields.io/badge/DRF-3.17-FF6C37?style=flat-square) | RESTful API layer |
| Auth | ![SimpleJWT](https://img.shields.io/badge/SimpleJWT-5.5-E91E63?style=flat-square) | JWT authentication |
| WebSocket | ![Channels](https://img.shields.io/badge/Channels-4.3-00BCD4?style=flat-square) | Real-time video streaming |
| ASGI Server | ![Daphne](https://img.shields.io/badge/Daphne-4.2-9C27B0?style=flat-square) | HTTP + WebSocket server |
| Computer Vision | ![OpenCV](https://img.shields.io/badge/OpenCV-4.11-5C3EE8?style=flat-square) | Video capture & image processing |
| AI Detection | ![Ultralytics](https://img.shields.io/badge/Ultralytics-8.4-2196F3?style=flat-square) | YOLOv11 object detection |
| Deep Learning | ![PyTorch](https://img.shields.io/badge/PyTorch-2.13-EE4C2C?style=flat-square) | Neural network backend |
| Package Manager | ![uv](https://img.shields.io/badge/uv-0.11-A86BDA?style=flat-square) | Fast Python dependency management |

### Frontend / 前端

| Category | Technology | Purpose |
|----------|-----------|---------|
| Framework | ![Vue](https://img.shields.io/badge/Vue-3.5-4FC08D?style=flat-square) | Reactive UI components |
| Build Tool | ![Vite](https://img.shields.io/badge/Vite-8.0-646CFF?style=flat-square) | Dev server & bundler |
| State Management | ![Pinia](https://img.shields.io/badge/Pinia-3.0-FFC107?style=flat-square) | Centralized store management |
| Routing | ![Vue Router](https://img.shields.io/badge/Router-5.1-4FC08D?style=flat-square) | SPA client-side routing |
| HTTP Client | ![Axios](https://img.shields.io/badge/Axios-1.17-5A29E4?style=flat-square) | API requests with JWT interceptor |
| Charts | ![Chart.js](https://img.shields.io/badge/Chart.js-4.5-FF6384?style=flat-square) | Detection statistics visualization |
| Fonts | Chakra Petch / JetBrains Mono | Display & monospace typography |

---

## 🚀 Quick Start / 快速开始

### Prerequisites / 环境要求

- ![Python](https://img.shields.io/badge/Python->=3.12-blue?style=flat-square) with **uv** installed
- ![Node.js](https://img.shields.io/badge/Node.js->=18-green?style=flat-square) with npm

> Install uv: `curl -LsSf https://astral.sh/uv/install.sh | sh`

### 1. Clone the repository / 克隆仓库

```bash
git clone https://github.com/Richard110206/MineGuard.git
cd MineGuard
```

### 2. Install dependencies / 安装依赖

```bash
# Backend (Python)
uv sync

# Frontend (Node.js)
cd frontend && npm install && cd ..
```

### 3. Database migration / 数据库迁移

```bash
cd backend
uv run python manage.py migrate
```

### 4. Start the server / 启动服务

```bash
# Terminal 1 — Backend (Django + Daphne)
make backend

# Terminal 2 — Frontend (Vite dev server)
make frontend
```

Or using individual commands:

```bash
# Backend
cd backend && uv run python manage.py runserver 0.0.0.0:8000

# Frontend
cd frontend && npm run dev
```

### 5. Access the platform / 访问平台

Open **http://localhost:5173** in your browser.

> Register a new account on the login page, then sign in to access the detection dashboard.

---

## 📁 Project Structure / 项目结构

```
MineGuard/
├── backend/                          # Django backend project
│   ├── accounts/                     # User authentication app
│   │   ├── serializers.py            # Register & User serializers
│   │   ├── urls.py                   # /api/auth/* endpoints
│   │   └── views.py                 # Register & Profile views
│   ├── config/                       # Django project configuration
│   │   ├── settings/
│   │   │   ├── base.py               # Base settings (JWT, DRF, Channels)
│   │   │   └── dev.py                # Development overrides
│   │   ├── asgi.py                   # ASGI application (Daphne)
│   │   └── urls.py                   # Root URL configuration
│   ├── detection/                    # Core detection app
│   │   ├── consumers.py             # WebSocket stream consumer
│   │   ├── models.py                 # Screenshot model
│   │   ├── serializers.py            # Stream & Screenshot serializers
│   │   ├── services/
│   │   │   ├── stream_service.py     # Video capture & broadcast
│   │   │   ├── yolo_service.py       # YOLO model loading & inference
│   │   │   └── statistics_service.py # Real-time detection statistics
│   │   ├── urls.py                   # /api/* endpoints
│   │   └── views.py                  # API views
│   ├── routing.py                    # WebSocket URL routing
│   └── manage.py                     # Django management script
├── frontend/                         # Vue 3 frontend
│   ├── src/
│   │   ├── components/
│   │   │   ├── layout/               # AppHeader
│   │   │   ├── screenshots/          # ScreenshotButton, ScreenshotGallery
│   │   │   ├── statistics/           # StatsDashboard, Charts, ClassTable
│   │   │   └── stream/               # VideoCanvas, StreamControls, StreamStatus
│   │   ├── composables/              # useCanvas.js
│   │   ├── router/                   # Vue Router with auth guards
│   │   ├── services/
│   │   │   ├── api.js                # Axios client with JWT interceptor
│   │   │   └── websocket.js          # WebSocket with auto-reconnect
│   │   ├── stores/                   # Pinia stores (auth, stream, statistics, screenshots)
│   │   └── views/
│   │       ├── DetectionView.vue     # Main detection dashboard
│   │       └── LoginView.vue          # Login & registration page
│   └── vite.config.js                # Vite dev server with backend proxy
├── models/                           # Custom YOLO model files (.pt)
├── media/                            # Uploaded media (screenshots)
├── pyproject.toml                    # Python project config (uv)
├── uv.lock                           # Dependency lockfile
├── Makefile                          # Development shortcuts
└── .gitignore
```

---

## 🔌 API Endpoints / 接口文档

### Authentication / 认证接口

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/auth/register/` | ❌ | Register a new user |
| POST | `/api/auth/token/` | ❌ | Obtain JWT access & refresh tokens |
| POST | `/api/auth/token/refresh/` | ❌ | Refresh access token |
| GET | `/api/auth/profile/` | ✅ | Get current user profile |

### Detection / 检测接口

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/api/models/` | ❌ | List available YOLO models |
| POST | `/api/stream/start/` | ✅ | Start video stream with detection |
| POST | `/api/stream/stop/` | ✅ | Stop active video stream |
| GET | `/api/statistics/` | ✅ | Get real-time detection statistics |
| POST | `/api/screenshot/` | ✅ | Capture current frame as screenshot |
| GET | `/api/screenshots/` | ✅ | List saved screenshots (latest 50) |

### WebSocket / 实时通信

| Protocol | Endpoint | Description |
|----------|----------|-------------|
| WS | `ws://localhost:8000/ws/stream/` | Real-time annotated video frames + statistics |

---

## 📜 License / 许可证

This project is licensed under the **MIT License**.

本项目基于 **MIT 许可证** 开源。

---

<div align="center">

**Built with ❤️ by MineGuard Team**

**China University of Mining and Technology — 中国矿业大学**

*矿井安全，智能守护*

</div>
