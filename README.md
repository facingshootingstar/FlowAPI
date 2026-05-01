# 📡 FlowAPI — API Marketplace & Gateway

> Create, publish, and manage APIs with built-in rate limiting, analytics, interactive playground, and auto-generated documentation. Built with FastAPI + vanilla JS.

[![Python](https://img.shields.io/badge/Python-3.10+-3776ab?logo=python)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?logo=fastapi)](https://fastapi.tiangolo.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-00d4aa.svg)](LICENSE)

---

## 🖥 About

**FlowAPI** is a mini API marketplace platform where you can:

- **Browse & create APIs** with a beautiful marketplace UI
- **Generate & manage API keys** with tier-based access (free/pro/enterprise)
- **Monitor analytics** — request counts, success rates, latency, and per-API usage
- **Test APIs interactively** with the built-in playground (like Postman in the browser)
- **Auto-generated docs** via Swagger UI and ReDoc

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🏪 **API Marketplace** | Browse, create, and manage API endpoints |
| 🔑 **Key Management** | Generate, revoke API keys with tier system |
| 📊 **Live Analytics** | Request logs, success rates, latency tracking |
| 🧪 **API Playground** | Test endpoints with interactive parameter inputs |
| 📄 **Auto Documentation** | Swagger UI + ReDoc at `/docs` and `/redoc` |
| ⚡ **Rate Limiting** | Configurable per-API rate limits |
| 🌙 **Premium Dark UI** | Modern glassmorphism dashboard |
| 🎯 **RESTful Design** | Clean API following best practices |

## 📂 Structure

```
FlowAPI/
├── backend/
│   ├── app/
│   │   ├── main.py           # FastAPI application
│   │   ├── core/config.py    # Settings
│   │   ├── models/database.py # In-memory data store
│   │   └── routers/
│   │       ├── apis.py       # API CRUD endpoints
│   │       ├── keys.py       # Key management
│   │       ├── analytics.py  # Usage analytics
│   │       └── playground.py # API testing
│   └── run.py
├── frontend/
│   ├── index.html            # Dashboard SPA
│   ├── style.css             # Premium dark theme
│   └── app.js                # Frontend logic
├── requirements.txt
└── LICENSE
```

## 🚀 Quick Start

```bash
git clone https://github.com/facingshootingstar/FlowAPI.git && cd FlowAPI
pip install -r requirements.txt
cd backend && python run.py
```

Open:
- **Dashboard**: [http://localhost:8000](http://localhost:8000)
- **Swagger Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## 🛠 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/v1/apis/` | List all APIs |
| `POST` | `/api/v1/apis/` | Create new API |
| `GET` | `/api/v1/apis/{id}` | Get API details |
| `DELETE` | `/api/v1/apis/{id}` | Delete API |
| `GET` | `/api/v1/keys/` | List API keys |
| `POST` | `/api/v1/keys/` | Generate new key |
| `DELETE` | `/api/v1/keys/{key}` | Revoke key |
| `GET` | `/api/v1/analytics/summary` | Usage summary |
| `GET` | `/api/v1/analytics/logs` | Request logs |
| `POST` | `/api/v1/playground/test` | Test API endpoint |

## 📄 License

MIT — [LICENSE](LICENSE)

---

<p align="center">
  <b>Built by <a href="https://github.com/facingshootingstar">facingshootingstar</a></b>
  <br/><sub>If you find this useful, consider giving it a ⭐</sub>
</p>
