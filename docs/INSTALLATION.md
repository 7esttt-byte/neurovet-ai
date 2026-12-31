# 📦 Installation Guide

## Prerequisites

- Python 3.9 or higher
- pip package manager
- Git

## Quick Install

```bash
# Clone repository
git clone https://github.com/7esttt-byte/neurovet-ai.git
cd neurovet-ai

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt
```

## Docker Install

```bash
# Build image
docker build -t neurovet-ai .

# Run container
docker run -p 8000:8000 neurovet-ai
```

## Verify Installation

```bash
# Run tests
pytest

# Start server
uvicorn api.main:app --reload

# Check health
curl http://localhost:8000/health
```

## Troubleshooting

### Issue: Module not found
**Solution**: Make sure you're in the virtual environment

### Issue: Port already in use
**Solution**: Change port with `--port 8001`

### Issue: TensorFlow Lite not found
**Solution**: Install with `pip install tflite-runtime`
