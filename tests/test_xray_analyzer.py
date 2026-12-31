"""
X-ray Analyzer Tests
"""

import pytest
import numpy as np
from PIL import Image
import io
from neurovet.xray.analyzer import XRayAnalyzer


@pytest.fixture
def analyzer():
    """Create analyzer instance"""
    return XRayAnalyzer()


@pytest.fixture
def sample_image_bytes():
    """Create sample image"""
    img = Image.new('RGB', (512, 512), color='gray')
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='JPEG')
    img_bytes.seek(0)
    return img_bytes.getvalue()


def test_analyzer_initialization(analyzer):
    """Test analyzer initializes correctly"""
    assert analyzer is not None
    assert len(analyzer.class_names) == 6
    assert analyzer.img_size == (224, 224)


def test_preprocess_image(analyzer, sample_image_bytes):
    """Test image preprocessing"""
    processed = analyzer.preprocess_image(sample_image_bytes)
    assert processed.shape == (1, 224, 224, 3)
    assert processed.dtype == np.float32
    assert processed.max() <= 1.0


def test_predict(analyzer, sample_image_bytes):
    """Test prediction"""
    result = analyzer.predict(sample_image_bytes)

    assert "diagnosis" in result
    assert "confidence" in result
    assert "recommendations" in result
    assert result["diagnosis"] in analyzer.class_names
    assert 0 <= result["confidence"] <= 1


def test_get_recommendations(analyzer):
    """Test recommendations generation"""
    recs = analyzer._get_recommendations("Pneumonia", 0.85)
    assert len(recs) > 0
    assert any("antibiotic" in r.lower() for r in recs)


def test_low_confidence_recommendations(analyzer):
    """Test low confidence handling"""
    recs = analyzer._get_recommendations("Pneumonia", 0.65)
    assert any("low confidence" in r.lower() for r in recs)
