import pytest
from src.models import (
    ProjectInput,
    MaturityInput,
    PriceRange,
    EstimationResult
)
from src.classification import classify_project, get_category_description
from src.org_maturity import calculate_maturity_multiplier, get_maturity_level_description
from src.estimation import (
    estimate_project_price,
    get_base_price_range,
    calculate_adjustment_percentage
)


class TestProjectInput:
    """Test suite for ProjectInput model."""

    def test_valid_input(self):
        """Test that valid inputs are accepted."""
        project = ProjectInput(impacto=2, clareza=3, escopo=1, urgencia=2)
        assert project.impacto == 2
        assert project.clareza == 3
        assert project.escopo == 1
        assert project.urgencia == 2

    def test_invalid_input_below_range(self):
        """Test that inputs below valid range are rejected."""
        with pytest.raises(ValueError, match="must be an integer between 1 and 3"):
            ProjectInput(impacto=0, clareza=2, escopo=2, urgencia=2)

    def test_invalid_input_above_range(self):
        """Test that inputs above valid range are rejected."""
        with pytest.raises(ValueError, match="must be an integer between 1 and 3"):
            ProjectInput(impacto=2, clareza=4, escopo=2, urgencia=2)

    def test_boundary_values(self):
        """Test boundary values (1 and 3)."""
        project_min = ProjectInput(impacto=1, clareza=1, escopo=1, urgencia=1)
        assert project_min.impacto == 1

        project_max = ProjectInput(impacto=3, clareza=3, escopo=3, urgencia=3)
        assert project_max.impacto == 3


class TestMaturityInput:
    """Test suite for MaturityInput model."""

    def test_valid_input(self):
        """Test that valid inputs are accepted."""
        maturity = MaturityInput(
            maturidade_dados=3,
            compliance=4,
            auditoria=2,
            complexidade_org=3
        )
        assert maturity.maturidade_dados == 3
        assert maturity.compliance == 4

    def test_invalid_input_below_range(self):
        """Test that inputs below valid range are rejected."""
        with pytest.raises(ValueError, match="must be an integer between 1 and 5"):
            MaturityInput(
                maturidade_dados=0,
                compliance=3,
                auditoria=3,
                complexidade_org=3
            )

    def test_invalid_input_above_range(self):
        """Test that inputs above valid range are rejected."""
        with pytest.raises(ValueError, match="must be an integer between 1 and 5"):
            MaturityInput(
                maturidade_dados=3,
                compliance=6,
                auditoria=3,
                complexidade_org=3
            )

    def test_boundary_values(self):
        """Test boundary values (1 and 5)."""
        maturity_min = MaturityInput(
            maturidade_dados=1,
            compliance=1,
            auditoria=1,
            complexidade_org=1
        )
        assert maturity_min.maturidade_dados == 1

        maturity_max = MaturityInput(
            maturidade_dados=5,
            compliance=5,
            auditoria=5,
            complexidade_org=5
        )
        assert maturity_max.maturidade_dados == 5


class TestPriceRange:
    """Test suite for PriceRange model."""

    def test_valid_price_range(self):
        """Test that valid price range is accepted."""
        price_range = PriceRange(min_price=5000.0, max_price=20000.0)
        assert price_range.min_price == 5000.0
        assert price_range.max_price == 20000.0

    def test_invalid_price_range(self):
        """Test that min > max is rejected."""
        with pytest.raises(ValueError, match="cannot be greater than"):
            PriceRange(min_price=20000.0, max_price=5000.0)

    def test_format_brl(self):
        """Test Brazilian Real formatting."""
        price_range = PriceRange(min_price=5000.0, max_price=20000.0)
        formatted = price_range.format_brl()
        assert "R$" in formatted
        assert "5,000.00" in formatted
        assert "20,000.00" in formatted


class TestClassification:
    """Test suite for project classification logic."""

    def test_classify_as_discovery(self):
        """Test classification as discovery project."""
        project = ProjectInput(impacto=1, clareza=1, escopo=1, urgencia=1)
        category, score = classify_project(project)
        assert category == "discovery"
        assert score <= 1.7

    def test_classify_as_poc(self):
        """Test classification as PoC project."""
        project = ProjectInput(impacto=2, clareza=2, escopo=2, urgencia=2)
        category, score = classify_project(project)
        assert category == "poc"
        assert 1.7 < score <= 2.4

    def test_classify_as_project(self):
        """Test classification as full project."""
        project = ProjectInput(impacto=3, clareza=3, escopo=3, urgencia=3)
        category, score = classify_project(project)
        assert category == "project"
        assert score > 2.4

    def test_classification_boundary_discovery_poc(self):
        """Test boundary between discovery and PoC."""
        project = ProjectInput(impacto=2, clareza=2, escopo=1, urgencia=2)
        category, score = classify_project(project)
        assert category in ["discovery", "poc"]

    def test_get_category_description(self):
        """Test category description retrieval."""
        desc = get_category_description("discovery")
        assert "Descoberta" in desc or "Discovery" in desc

        desc = get_category_description("poc")
        assert "PoC" in desc or "Conceito" in desc

        desc = get_category_description("project")
        assert "Projeto" in desc or "Completo" in desc


class TestMaturityAssessment:
    """Test suite for maturity assessment logic."""

    def test_minimum_multiplier(self):
        """Test minimum complexity multiplier."""
        maturity = MaturityInput(
            maturidade_dados=1,
            compliance=1,
            auditoria=1,
            complexidade_org=1
        )
        multiplier, score = calculate_maturity_multiplier(maturity)
        assert 1.0 <= multiplier <= 1.3
        assert score >= 1.0

    def test_maximum_multiplier(self):
        """Test maximum complexity multiplier."""
        maturity = MaturityInput(
            maturidade_dados=5,
            compliance=5,
            auditoria=5,
            complexidade_org=5
        )
        multiplier, score = calculate_maturity_multiplier(maturity)
        assert 2.3 <= multiplier <= 2.5
        assert score <= 5.0

    def test_medium_multiplier(self):
        """Test medium complexity multiplier."""
        maturity = MaturityInput(
            maturidade_dados=3,
            compliance=3,
            auditoria=3,
            complexidade_org=3
        )
        multiplier, score = calculate_maturity_multiplier(maturity)
        assert 1.5 <= multiplier <= 2.0

    def test_get_maturity_level_description(self):
        """Test maturity level description retrieval."""
        desc_low = get_maturity_level_description(1.1)
        assert "Baixa" in desc_low or "complexidade" in desc_low.lower()

        desc_high = get_maturity_level_description(2.4)
        assert "Alta" in desc_high or "Enterprise" in desc_high


class TestEstimation:
    """Test suite for price estimation logic."""

    def test_estimate_discovery_base(self):
        """Test discovery estimation with base multiplier."""
        price_range = estimate_project_price("discovery", 1.0)
        assert price_range.min_price == 5000.0
        assert price_range.max_price == 20000.0

    def test_estimate_poc_base(self):
        """Test PoC estimation with base multiplier."""
        price_range = estimate_project_price("poc", 1.0)
        assert price_range.min_price == 15000.0
        assert price_range.max_price == 60000.0

    def test_estimate_project_base(self):
        """Test full project estimation with base multiplier."""
        price_range = estimate_project_price("project", 1.0)
        assert price_range.min_price == 50000.0
        assert price_range.max_price == 250000.0

    def test_estimate_with_multiplier(self):
        """Test estimation with complexity multiplier."""
        price_range = estimate_project_price("discovery", 2.0)
        assert price_range.min_price == 10000.0
        assert price_range.max_price == 40000.0

    def test_invalid_multiplier_low(self):
        """Test that multiplier below 1.0 is rejected."""
        with pytest.raises(ValueError, match="must be between 1.0 and 2.5"):
            estimate_project_price("discovery", 0.5)

    def test_invalid_multiplier_high(self):
        """Test that multiplier above 2.5 is rejected."""
        with pytest.raises(ValueError, match="must be between 1.0 and 2.5"):
            estimate_project_price("discovery", 3.0)

    def test_get_base_price_range(self):
        """Test base price range retrieval."""
        base_range = get_base_price_range("poc")
        assert base_range.min_price == 15000.0
        assert base_range.max_price == 60000.0

    def test_calculate_adjustment_percentage(self):
        """Test adjustment percentage calculation."""
        assert calculate_adjustment_percentage(1.0) == 0.0
        assert calculate_adjustment_percentage(1.5) == 50.0
        assert calculate_adjustment_percentage(2.0) == 100.0


class TestEstimationResult:
    """Test suite for EstimationResult model."""

    def test_create_estimation_result(self):
        """Test creation of complete estimation result."""
        price_range = PriceRange(min_price=5000.0, max_price=20000.0)
        result = EstimationResult(
            category="discovery",
            maturity_multiplier=1.2,
            price_range=price_range,
            project_score=1.5,
            maturity_score=2.0
        )

        assert result.category == "discovery"
        assert result.maturity_multiplier == 1.2
        assert result.project_score == 1.5
        assert result.maturity_score == 2.0

    def test_estimation_result_report(self):
        """Test report generation."""
        price_range = PriceRange(min_price=5000.0, max_price=20000.0)
        result = EstimationResult(
            category="discovery",
            maturity_multiplier=1.2,
            price_range=price_range,
            project_score=1.5,
            maturity_score=2.0
        )

        report = result.to_report()
        assert "RELATÓRIO" in report
        assert "discovery" in report.lower()
        assert "1.2" in report


class TestIntegration:
    """Integration tests for complete workflow."""

    def test_complete_workflow_discovery(self):
        """Test complete estimation workflow for discovery project."""
        project = ProjectInput(impacto=1, clareza=1, escopo=1, urgencia=1)
        maturity = MaturityInput(
            maturidade_dados=1,
            compliance=1,
            auditoria=1,
            complexidade_org=1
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

        assert result.category == "discovery"
        assert 1.0 <= result.maturity_multiplier <= 1.3
        assert result.price_range.min_price >= 5000.0

    def test_complete_workflow_project(self):
        """Test complete estimation workflow for full project."""
        project = ProjectInput(impacto=3, clareza=3, escopo=3, urgencia=3)
        maturity = MaturityInput(
            maturidade_dados=5,
            compliance=5,
            auditoria=5,
            complexidade_org=5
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

        assert result.category == "project"
        assert 2.3 <= result.maturity_multiplier <= 2.5
        assert result.price_range.min_price >= 100000.0
