<div align="center">

# 🧠🐾 NeuroVet AI

### AI-Powered Veterinary Diagnosis System

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104%2B-green?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com)
[![TensorFlow Lite](https://img.shields.io/badge/TFLite-2.14%2B-orange?style=for-the-badge&logo=tensorflow)](https://tensorflow.org)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

**Revolutionary AI system for veterinary diagnosis using X-ray analysis**

</div>

---

## 🌟 Features

- 🩻 **X-ray Analysis**: Deep learning-based radiograph interpretation
- 🧠 **Multi-class Detection**: Detects 6+ conditions automatically
- 💊 **Treatment Recommendations**: Evidence-based suggestions
- 📊 **Confidence Scoring**: Reliability metrics for each diagnosis
- 🚀 **Production Ready**: RESTful API with comprehensive docs

---

## 🚀 Quick Start

### Installation

```bash
# Clone repository
git clone https://github.com/7esttt-byte/neurovet-ai.git
cd neurovet-ai

# Install dependencies
pip install -r requirements.txt

# Run API server
uvicorn api.main:app --reload
```

### Docker

```bash
# Build image
docker build -t neurovet-ai .

# Run container
docker run -p 8000:8000 neurovet-ai
```

---

## 📚 API Documentation

### Interactive Docs
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Endpoints

#### Analyze X-ray
```bash
curl -X POST "http://localhost:8000/api/v1/analyze/xray" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@xray_image.jpg"
```

**Response:**
```json
{
  "diagnosis": "Pneumonia",
  "confidence": 0.92,
  "recommendations": [
    "Start antibiotic therapy immediately",
    "Monitor respiratory rate",
    "Follow-up X-ray in 1-2 weeks"
  ],
  "model_type": "tflite"
}
```

#### Health Check
```bash
curl http://localhost:8000/health
```

---

## 🧠 Supported Conditions

| Condition | Description | Typical Confidence |
|-----------|-------------|-------------------|
| Normal | No abnormalities detected | 85-95% |
| Pneumonia | Lung infection/inflammation | 80-92% |
| Fracture | Bone fractures | 85-95% |
| Arthritis | Joint inflammation | 75-88% |
| Tumor | Abnormal growths | 70-85% |
| Cardiomegaly | Enlarged heart | 80-90% |

---

## 🏗️ Architecture

```
┌─────────────────────────────────────┐
│         Client (Web/Mobile)         │
└─────────────┬───────────────────────┘
              │
              ▼
┌─────────────────────────────────────┐
│      FastAPI REST API               │
│  ┌─────────────────────────────┐    │
│  │  /api/v1/analyze/xray       │    │
│  │  /health                    │    │
│  └─────────────────────────────┘    │
└─────────────┬───────────────────────┘
              │
              ▼
┌─────────────────────────────────────┐
│      XRayAnalyzer Engine            │
│  ┌─────────────────────────────┐    │
│  │  Image Preprocessing        │    │
│  │  TensorFlow Lite Model      │    │
│  │  Post-processing            │    │
│  └─────────────────────────────┘    │
└─────────────┬───────────────────────┘
              │
              ▼
┌─────────────────────────────────────┐
│      Diagnosis & Recommendations    │
└─────────────────────────────────────┘
```

---

## 🧪 Testing

```bash
# Run tests
pytest

# With coverage
pytest --cov=neurovet --cov-report=html
```

---

## 📦 Deployment

### Production

```bash
# Using Docker Compose
docker-compose up -d

# Using Kubernetes
kubectl apply -f k8s/
```

### Cloud Platforms

- **AWS**: Use ECS or EKS
- **GCP**: Use Cloud Run or GKE
- **Azure**: Use Container Instances or AKS

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](docs/CONTRIBUTING.md) first.

---

## 📄 License

MIT License - see [LICENSE](LICENSE)

---

## 👨‍⚕️ Author

**Dr. Wissam Abdul Rasool Saber**
- Senior Chief Veterinarian
- AI Researcher
- Full-Stack Developer

---

<div align="center">

**⭐ Star this repo if you find it useful! ⭐**

</div>
