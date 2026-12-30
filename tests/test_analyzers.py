"""
Tests for NeuroVet AI analyzers
"""

import pytest
from neurovet.xray.analyzer import XRayAnalyzer
from neurovet.lab.analyzer import LabAnalyzer


class TestXRayAnalyzer:
    """Test X-ray analyzer"""

    def test_initialization(self):
        analyzer = XRayAnalyzer()
        assert analyzer is not None
        assert len(analyzer.class_names) == 6

    def test_predict(self):
        analyzer = XRayAnalyzer()
        result = analyzer.predict("test.jpg")
        assert "diagnosis" in result
        assert "confidence" in result
        assert 0 <= result["confidence"] <= 1


class TestLabAnalyzer:
    """Test lab analyzer"""

    def test_initialization(self):
        analyzer = LabAnalyzer()
        assert analyzer is not None
        assert "dog" in analyzer.reference_ranges

    def test_normal_results(self):
        analyzer = LabAnalyzer()
        results = {"WBC": 8.5, "Glucose": 95}
        analysis = analyzer.analyze(results, species="dog")
        assert analysis["status"] == "normal"

    def test_abnormal_results(self):
        analyzer = LabAnalyzer()
        results = {"WBC": 20.0, "Glucose": 300}
        analysis = analyzer.analyze(results, species="dog")
        assert analysis["status"] == "abnormal"
        assert len(analysis["abnormal_values"]) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
