"""Scoring and classification logic for disruption readiness assessment."""

from typing import Dict, List


def calculate_odrs(scores: Dict[str, int]) -> float:
    """Calculate Overall Disruption Readiness Score as average of dimension scores.
    
    Args:
        scores: Dictionary mapping dimension id to integer score (1-5)
        
    Returns:
        Average score rounded to 2 decimal places
    """
    if not scores:
        return 0.0
    return round(sum(scores.values()) / len(scores), 2)


def classify_odrs(odrs: float) -> Dict[str, str]:
    """Classify ODRS into readiness categories with strategic implications.
    
    Args:
        odrs: Overall Disruption Readiness Score (1.0-5.0)
        
    Returns:
        Dictionary with label, color, and implication
    """
    if odrs < 2.0:
        return {
            "label": "High Risk",
            "color": "#C0392B",
            "implication": "The organization faces severe vulnerability to disruption and requires urgent strategic intervention."
        }
    elif odrs < 3.0:
        return {
            "label": "Moderate Risk",
            "color": "#E67E22",
            "implication": "The organization shows awareness of disruption but lacks consistent execution across critical dimensions."
        }
    elif odrs < 4.0:
        return {
            "label": "Moderate-High Readiness",
            "color": "#2E86AB",
            "implication": "The organization demonstrates solid foundations for disruption response with room for improvement in specific areas."
        }
    else:
        return {
            "label": "High Readiness",
            "color": "#1E8449",
            "implication": "The organization exhibits strong capabilities across dimensions and is well-positioned to navigate disruption."
        }


def get_weakest_dimensions(scores: Dict[str, int], n: int = 2) -> List[str]:
    """Identify the dimensions with the lowest scores.
    
    Args:
        scores: Dictionary mapping dimension id to integer score
        n: Number of weakest dimensions to return
        
    Returns:
        List of dimension ids with lowest scores
    """
    sorted_dims = sorted(scores.items(), key=lambda x: x[1])
    return [dim_id for dim_id, _ in sorted_dims[:n]]
