"""
Lab Results Analysis Module
Automated interpretation of veterinary lab tests
"""

from typing import Dict, List
import logging

logger = logging.getLogger(__name__)


class LabAnalyzer:
    """Lab results analyzer with species-specific reference ranges"""

    def __init__(self):
        """Initialize with reference ranges"""
        self.reference_ranges = {
            "dog": {
                "WBC": {"min": 4.0, "max": 15.0},
                "RBC": {"min": 5.5, "max": 8.5},
                "Glucose": {"min": 70, "max": 150},
                "Creatinine": {"min": 0.5, "max": 1.8},
            },
            "cat": {
                "WBC": {"min": 3.5, "max": 16.0},
                "RBC": {"min": 5.0, "max": 10.0},
                "Glucose": {"min": 60, "max": 130},
                "Creatinine": {"min": 0.6, "max": 2.0},
            },
        }

    def analyze(self, results: Dict[str, float], species: str = "dog") -> Dict:
        """
        Analyze lab results

        Args:
            results: Dictionary of test names and values
            species: Animal species

        Returns:
            Analysis with abnormal values flagged
        """
        if species not in self.reference_ranges:
            species = "dog"

        ref_ranges = self.reference_ranges[species]
        abnormal = []

        for test, value in results.items():
            if test in ref_ranges:
                ref = ref_ranges[test]
                if value < ref["min"] or value > ref["max"]:
                    abnormal.append({
                        "test": test,
                        "value": value,
                        "reference_range": f"{ref['min']}-{ref['max']}",
                        "status": "high" if value > ref["max"] else "low"
                    })

        return {
            "species": species,
            "status": "abnormal" if abnormal else "normal",
            "abnormal_values": abnormal,
            "recommendations": ["Consult veterinarian"] if abnormal else ["Continue monitoring"]
        }
