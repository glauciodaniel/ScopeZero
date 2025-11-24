#!/usr/bin/env python3
"""
Manual test runner for when pytest is not available.
This script runs basic validation tests on the core functionality.
"""

import sys
from src.models import ProjectInput, MaturityInput, PriceRange, EstimationResult
from src.classification import classify_project
from src.org_maturity import calculate_maturity_multiplier
from src.estimation import estimate_project_price


def test_models():
    """Test data models."""
    print("Testing models...")

    project = ProjectInput(impacto=2, clareza=2, escopo=2, urgencia=2)
    assert project.impacto == 2

    maturity = MaturityInput(
        maturidade_dados=3,
        compliance=3,
        auditoria=3,
        complexidade_org=3
    )
    assert maturity.compliance == 3

    price_range = PriceRange(min_price=5000.0, max_price=20000.0)
    assert price_range.min_price == 5000.0
    assert "R$" in price_range.format_brl()

    print("  ✓ Models test passed")


def test_classification():
    """Test project classification."""
    print("Testing classification...")

    project_low = ProjectInput(impacto=1, clareza=1, escopo=1, urgencia=1)
    category, score = classify_project(project_low)
    assert category == "discovery"
    assert score <= 1.7

    project_high = ProjectInput(impacto=3, clareza=3, escopo=3, urgencia=3)
    category, score = classify_project(project_high)
    assert category == "project"
    assert score > 2.4

    print("  ✓ Classification test passed")


def test_maturity():
    """Test maturity assessment."""
    print("Testing maturity assessment...")

    maturity_low = MaturityInput(
        maturidade_dados=1,
        compliance=1,
        auditoria=1,
        complexidade_org=1
    )
    multiplier, score = calculate_maturity_multiplier(maturity_low)
    assert 1.0 <= multiplier <= 1.3

    maturity_high = MaturityInput(
        maturidade_dados=5,
        compliance=5,
        auditoria=5,
        complexidade_org=5
    )
    multiplier, score = calculate_maturity_multiplier(maturity_high)
    assert 2.3 <= multiplier <= 2.5

    print("  ✓ Maturity assessment test passed")


def test_estimation():
    """Test price estimation."""
    print("Testing estimation...")

    price_range = estimate_project_price("discovery", 1.0)
    assert price_range.min_price == 5000.0
    assert price_range.max_price == 20000.0

    price_range = estimate_project_price("discovery", 2.0)
    assert price_range.min_price == 10000.0
    assert price_range.max_price == 40000.0

    print("  ✓ Estimation test passed")


def test_integration():
    """Test complete workflow."""
    print("Testing integration...")

    project = ProjectInput(impacto=2, clareza=2, escopo=2, urgencia=2)
    maturity = MaturityInput(
        maturidade_dados=3,
        compliance=3,
        auditoria=3,
        complexidade_org=3
    )

    category, project_score = classify_project(project)
    multiplier, maturity_score = calculate_maturity_multiplier(maturity)
    price_range = estimate_project_price(category, multiplier)

    result = EstimationResult(
        category=category,
        maturity_multiplier=multiplier,
        price_range=price_range,
        project_score=project_score,
        maturity_score=maturity_score
    )

    assert result.category in ["discovery", "poc", "project"]
    assert 1.0 <= result.maturity_multiplier <= 2.5
    assert result.price_range.min_price > 0

    report = result.to_report()
    assert "RELATÓRIO" in report

    print("  ✓ Integration test passed")


def main():
    """Run all tests."""
    print("\n" + "=" * 70)
    print(" RUNNING VALIDATION TESTS")
    print("=" * 70 + "\n")

    try:
        test_models()
        test_classification()
        test_maturity()
        test_estimation()
        test_integration()

        print("\n" + "=" * 70)
        print(" ALL TESTS PASSED!")
        print("=" * 70 + "\n")
        return 0

    except AssertionError as e:
        print(f"\n  ✗ Test failed: {e}")
        return 1
    except Exception as e:
        print(f"\n  ✗ Unexpected error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
