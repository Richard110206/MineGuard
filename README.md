<div align="center">

# 🛡️ MineGuard

**Real-time Mine Safety Monitoring Platform**

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Django](https://img.shields.io/badge/Django-5.2-092E20?style=flat-square&logo=django&logoColor=white)](https://djangoproject.com)
[![Vue](https://img.shields.io/badge/Vue-3.5-4FC08D?style=flat-square&logo=vuedotjs&logoColor=white)](https://vuejs.org)
[![YOLOv11](https://img.shields.io/badge/YOLOv11-8.4-2196F3?style=flat-square)](https://ultralytics.com)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.13-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)](https://pytorch.org)

[![uv](https://img.shields.io/badge/uv-0.11-A86BDA?style=flat-square)](https://docs.astral.sh/uv/)
[![Vite](https://img.shields.io/badge/Vite-8.0-646CFF?style=flat-square&logo=vite&logoColor=white)](https://vitejs.dev)
[![Pinia](https://img.shields.io/badge/Pinia-3.0-FFC107?style=flat-square)](https://pinia.vuejs.org)
[![DRF](https://img.shields.io/badge/DRF-3.17-FF6C37?style=flat-square)](https://www.django-rest-framework.org)
[![SimpleJWT](https://img.shields.io/badge/JWT-5.5-E91E63?style=flat-square)](https://django-rest-framework-simplejwt.readthedocs.io)
[![Channels](https://img.shields.io/badge/Channels-4.3-00BCD4?style=flat-square)](https://channels.readthedocs.io)

[![License](https://img.shields.io/badge/License-MIT-F5A623?style=flat-square)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-macOS%20|%20Linux-lightgrey?style=flat-square)]()

**[中文文档](README.zh.md)**

*A collaborative project by **China University of Mining and Technology***

</div>

---

## 📖 Overview

MineGuard is a real-time safety monitoring platform designed for **underground mine environments**. It leverages **YOLOv11** object detection to analyze live video streams from surveillance cameras, enabling automatic identification of safety violations — such as missing safety helmets, unauthorized zone entry, and personnel overcrowding.

The system features a **dark-themed tactical dashboard** inspired by surveillance command centers, providing administrators with an intuitive interface for continuous safety oversight. With WebSocket-powered real-time video streaming, JWT-based user authentication, and an extensible service architecture, MineGuard bridges the gap between cutting-edge AI detection and practical industrial safety management.

---

## ✨ Features

### 🎯 Real-time Object Detection
- Live video stream analysis via **WebSocket** (base64 JPEG frames)
- Configurable YOLOv11 model variants: `yolo11n / s / m / l / x` + custom `.pt` models
- Adjustable **confidence threshold** and **target FPS** settings
- Thread-safe model caching with lazy loading
- Automatic camera & stream reconnection on failure

### 🔐 User Authentication
- **JWT-based** authentication via SimpleJWT (access + refresh tokens)
- User registration with encrypted password storage
- Token auto-attachment via Axios request interceptor
- Protected API endpoints with automatic 401 redirect
- Session persistence across page refreshes (localStorage)

### 📊 Safety Monitoring Dashboard
- Real-time statistics: **frames, objects, FPS, average objects/frame**
- **Object count chart** — horizontal bar chart by detected class
- **Confidence distribution** — detection confidence histogram
- **Class table** — sortable results with counts and percentages
- Elapsed time tracking per detection session

### 📸 Evidence Capture
- One-click screenshot capture (hotkey **Space**)
- Screenshots stored with detection metadata (JSON)
- Scrollable thumbnail gallery with timestamps
- Persistent storage via Django ORM (SQLite3)

### ⚡ Architecture Highlights

| Layer | Technology | Detail |
|-------|-----------|--------|
| Video Streaming | Django Channels | InMemoryChannelLayer over WebSocket |
| Frame Rendering | HTML5 Canvas | base64 JPEG decode + `drawImage` |
| AI Inference | Ultralytics YOLOv11 | Thread-safe singleton model cache |
| Concurrency | Threading Locks | Race condition guard on stream start/stop |
| WS Reconnect | Exponential Backoff | Max 10 retries, 30s ceiling |
| Camera Reconnect | OpenCV | Auto-reconnect after 30 consecutive failures |
| Auth Flow | SimpleJWT + Axios | Request/response interceptor pipeline |

---

## 🏗️ Architecture

```
┌───────────────────────────────────────────────────────────────────┐
│                     Frontend · Vue 3 + Vite                         │
│                                                                    │
│  ┌───────────┐  ┌───────────────┐  ┌───────────────────────────┐ │
│  │ LoginView  │  │ DetectionView │  │ StatsDashboard / Charts   │ │
│  └─────┬─────┘  └──────┬────────┘  └───────────┬───────────────┘ │
│        │               │                        │                  │
│  ┌─────┴───────────────┴────────────────────────┴────────────┐ │
│  │  Pinia Stores        Axios Client         WebSocket Client   │ │
│  │  auth · stream ·     JWT interceptor      auto-reconnect    │ │
│  │  statistics ·        401 redirect                           │ │
│  │  screenshots                                                │ │
│  └─────────┬──────────────────┬──────────────────┬──────────────┘ │
└────────────┼──────────────────┼──────────────────┼────────────────┘
             │ HTTP (REST)      │ WebSocket (ws://)
             ▼                  ▼
┌───────────────────────────────────────────────────────────────────┐
│                   Backend · Django 5.2 + Daphne ASGI              │
│                                                                    │
│  ┌──────────────┐  ┌────────────────┐  ┌───────────────────────┐ │
│  │  accounts    │  │  detection     │  │  Channels             │ │
│  │  JWT auth    │  │  REST API      │  │  StreamConsumer       │ │
│  │  register    │  │  stream ctrl   │  │  group_send("stream")  │ │
│  │  profile     │  │  screenshots  │  │                       │ │
│  └──────────────┘  └──────┬─────────┘  └───────────┬───────────┘ │
│                           │                        │              │
│  ┌────────────────────────┴────────────────────────┴───────────┐ │
│  │                  Service Layer (Singletons)                   │ │
│  │  ┌──────────────┐  ┌──────────────────┐  ┌──────────────┐  │ │
│  │  │ YOLOService  │  │ StreamService     │  │ StatsService │  │ │
│  │  │ Model load   │  │ VideoCapture      │  │ Counter      │  │ │
│  │  │ Inference    │  │ Capture loop      │  │ Accumulators │  │ │
│  │  │ Thread-safe  │  │ JPEG encode       │  │ FPS tracker  │  │ │
│  │  └──────────────┘  │ Thread-safe       │  └──────────────┘  │ │
│  │                    └──────────────────┘                     │ │
│  └───────────────────────────┬──────────────────────────────────┘ │
│                              │                                    │
│  ┌───────────────────────────┴──────────────────────────────────┐ │
│  │          SQLite3 · Media Storage · Django Admin              │ │
│  └─────────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌───────────────────────────────────────────────────────────────────┐
│               Camera / Video Source · OpenCV                       │
│          Webcam (index 0) · RTSP stream · Video file              │
└───────────────────────────────────────────────────────────────────┘
```

---

## 🛠️ Tech Stack

### Backend

| Category | Technology | Version |
|----------|-----------|---------|
| Web Framework | Django | 5.2 |
| REST API | Django REST Framework | 3.17 |
| Authentication | SimpleJWT | 5.5 |
| WebSocket | Django Channels | 4.3 |
| ASGI Server | Daphne | 4.2 |
| Computer Vision | OpenCV | 4.11 |
| AI Detection | Ultralytics (YOLOv11) | 8.4 |
| Deep Learning | PyTorch | 2.13 |
| Package Manager | uv | 0.11 |

### Frontend

| Category | Technology | Version |
|----------|-----------|---------|
| UI Framework | Vue | 3.5 |
| Build Tool | Vite | 8.0 |
| State Management | Pinia | 3.0 |
| Routing | Vue Router | 5.1 |
| HTTP Client | Axios | 1.17 |
| Charts | Chart.js + vue-chartjs | 4.5 |
| Display Font | Chakra Petch | — |
| Mono Font | JetBrains Mono | — |

---

## 🚀 Quick Start

### Prerequisites

- **Python** >= 3.12 with [uv](https://docs.astral.sh/uv/) installed
- **Node.js** >= 18 with npm

```bash
# Install uv (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 1. Clone

```bash
git clone https://github.com/Richard110206/MineGuard.git
cd MineGuard
```

### 2. Install Dependencies

```bash
# Backend
uv sync

# Frontend
cd frontend && npm install && cd ..
```

### 3. Database Migration

```bash
cd backend
uv run python manage.py migrate
```

### 4. Start

```bash
# Terminal 1 — Backend
make backend

# Terminal 2 — Frontend
make frontend
```

### 5. Access

Open **http://localhost:5173** — register a new account and sign in.

---

## 📁 Project Structure

```
MineGuard/
├── backend/                           # Django backend
│   ├── accounts/                      # Auth app (JWT register/login)
│   ├── config/                        # Project config & settings
│   ├── detection/                     # Core detection app
│   │   ├── consumers.py               # WebSocket stream consumer
│   │   ├── models.py                  # Screenshot model
│   │   ├── serializers.py             # API serializers
│   │   ├── services/
│   │   │   ├── stream_service.py      # Video capture & broadcast
│   │   │   ├── yolo_service.py        # YOLO model & inference
│   │   │   └── statistics_service.py  # Real-time stats accumulator
│   │   ├── urls.py                    # REST API endpoints
│   │   └── views.py                   # API views
│   ├── routing.py                     # WebSocket URL routing
│   └── manage.py                      # Django management CLI
├── frontend/                          # Vue 3 SPA
│   └── src/
│       ├── components/                # UI components
│       │   ├── layout/                #   AppHeader
│       │   ├── screenshots/           #   ScreenshotButton, Gallery
│       │   ├── statistics/            #   Dashboard, Charts, Table
│       │   └── stream/                #   VideoCanvas, Controls, Status
│       ├── composables/               # useCanvas.js
│       ├── router/                    # Vue Router + auth guards
│       ├── services/                  # Axios API + WebSocket client
│       ├── stores/                    # Pinia (auth, stream, stats, screenshots)
│       └── views/                     # DetectionView, LoginView
├── models/                            # Custom YOLO models (.pt)
├── media/                             # Uploaded screenshots
├── pyproject.toml                     # Python dependencies (uv)
├── Makefile                           # Dev shortcuts
└── .gitignore
```

---

## 🔌 API Reference

### Authentication

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| `POST` | `/api/auth/register/` | ❌ | Register a new user |
| `POST` | `/api/auth/token/` | ❌ | Obtain JWT tokens |
| `POST` | `/api/auth/token/refresh/` | ❌ | Refresh access token |
| `GET` | `/api/auth/profile/` | ✅ | Current user profile |

### Detection

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| `GET` | `/api/models/` | ❌ | List available YOLO models |
| `POST` | `/api/stream/start/` | ✅ | Start detection stream |
| `POST` | `/api/stream/stop/` | ✅ | Stop detection stream |
| `GET` | `/api/statistics/` | ✅ | Real-time statistics |
| `POST` | `/api/screenshot/` | ✅ | Capture screenshot |
| `GET` | `/api/screenshots/` | ✅ | List screenshots |

### WebSocket

| Protocol | Endpoint | Description |
|----------|----------|-------------|
| `WS` | `ws://host:8000/ws/stream/` | Real-time annotated frames + stats |

---

## 📜 License

This project is licensed under the **MIT License**.

---

<div align="center">

**Built with ❤️ by MineGuard Team**

*China University of Mining and Technology*

**Mining Safety · Intelligent Protection**

</div>
