"""Unit tests for scorer module."""

import pytest
from analyzer.scorer import calculate_odrs, classify_odrs, get_weakest_dimensions


def test_calculate_odrs_returns_correct_average():
    """Test that ODRS calculation returns correct average."""
    scores = {"D1": 3, "D2": 4, "D3": 5}
    assert calculate_odrs(scores) == 4.0


def test_calculate_odrs_all_ones():
    """Test ODRS calculation with all minimum scores."""
    scores = {f"D{i}": 1 for i in range(1, 9)}
    assert calculate_odrs(scores) == 1.0


def test_calculate_odrs_all_fives():
    """Test ODRS calculation with all maximum scores."""
    scores = {f"D{i}": 5 for i in range(1, 9)}
    assert calculate_odrs(scores) == 5.0


def test_classify_odrs_high_risk():
    """Test classification for high risk range."""
    result = classify_odrs(1.5)
    assert result["label"] == "High Risk"
    assert result["color"] == "#C0392B"


def test_classify_odrs_moderate_risk():
    """Test classification for moderate risk range."""
    result = classify_odrs(2.5)
    assert result["label"] == "Moderate Risk"
    assert result["color"] == "#E67E22"


def test_classify_odrs_moderate_high_readiness():
    """Test classification for moderate-high readiness range."""
    result = classify_odrs(3.5)
    assert result["label"] == "Moderate-High Readiness"
    assert result["color"] == "#2E86AB"


def test_classify_odrs_high_readiness():
    """Test classification for high readiness range."""
    result = classify_odrs(4.5)
    assert result["label"] == "High Readiness"
    assert result["color"] == "#1E8449"


def test_get_weakest_dimensions_returns_correct_ids():
    """Test that weakest dimensions are correctly identified."""
    scores = {"D1": 5, "D2": 2, "D3": 4, "D4": 1, "D5": 3}
    weakest = get_weakest_dimensions(scores, n=2)
    assert weakest == ["D4", "D2"]


def test_get_weakest_dimensions_with_ties():
    """Test weakest dimensions when all scores are equal."""
    scores = {"D1": 3, "D2": 3, "D3": 3, "D4": 3}
    weakest = get_weakest_dimensions(scores, n=2)
    assert len(weakest) == 2
    assert all(dim_id in scores for dim_id in weakest)


def test_classify_odrs_high_readiness():
    """Test classification for high readiness range."""
    result = classify_odrs(4.5)
    assert result["label"] == "High Readiness"
    assert result["color"] == "#1E8449"


def test_get_weakest_dimensions_returns_correct_ids():
    """Test that weakest dimensions are correctly identified."""
    scores = {"D1": 5, "D2": 2, "D3": 4, "D4": 1, "D5": 3}
    weakest = get_weakest_dimensions(scores, n=2)
    assert weakest == ["D4", "D2"]


def test_get_weakest_dimensions_with_ties():
    """Test weakest dimensions when all scores are equal."""
    scores = {"D1": 3, "D2": 3, "D3": 3, "D4": 3}
    weakest = get_weakest_dimensions(scores, n=2)
    assert len(weakest) == 2
    assert all(dim_id in scores for dim_id in weakest)
