# 📚 Usage Guide

## API Endpoints

### Health Check
```bash
curl http://localhost:8000/health
```

### Analyze X-ray
```bash
curl -X POST "http://localhost:8000/api/v1/analyze/xray" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@xray.jpg"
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
  ]
}
```

### Get Supported Classes
```bash
curl http://localhost:8000/api/v1/classes
```

## Python SDK

```python
import requests

# Analyze X-ray
with open("xray.jpg", "rb") as f:
    response = requests.post(
        "http://localhost:8000/api/v1/analyze/xray",
        files={"file": f}
    )
    result = response.json()
    print(f"Diagnosis: {result['diagnosis']}")
    print(f"Confidence: {result['confidence']:.2%}")
```

## Integration Examples

### With Flask
```python
from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route("/analyze", methods=["POST"])
def analyze():
    file = request.files["xray"]
    response = requests.post(
        "http://localhost:8000/api/v1/analyze/xray",
        files={"file": file}
    )
    return jsonify(response.json())
```

### With Django
```python
from django.http import JsonResponse
import requests

def analyze_xray(request):
    if request.method == "POST":
        file = request.FILES["xray"]
        response = requests.post(
            "http://localhost:8000/api/v1/analyze/xray",
            files={"file": file}
        )
        return JsonResponse(response.json())
```
