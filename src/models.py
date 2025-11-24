from dataclasses import dataclass
from typing import Literal


ProjectCategory = Literal["discovery", "poc", "project"]


@dataclass
class ProjectInput:
    """
    Input data for project classification.

    All fields use a scale of 1-3 where:
    1 = Low
    2 = Medium
    3 = High

    Attributes:
        impacto: Business impact expected from the project (1-3)
        clareza: Clarity of project requirements and objectives (1-3)
        escopo: Scope size and complexity (1-3)
        urgencia: Time sensitivity and urgency level (1-3)
    """
    impacto: int
    clareza: int
    escopo: int
    urgencia: int

    def __post_init__(self) -> None:
        """Validate that all inputs are within the valid range of 1-3."""
        for field_name in ['impacto', 'clareza', 'escopo', 'urgencia']:
            value = getattr(self, field_name)
            if not isinstance(value, int) or value < 1 or value > 3:
                raise ValueError(f"{field_name} must be an integer between 1 and 3, got {value}")


@dataclass
class MaturityInput:
    """
    Input data for organizational maturity assessment.

    All fields use a scale of 1-5 where:
    1 = Very Low / Ad-hoc
    2 = Low / Initial
    3 = Medium / Defined
    4 = High / Managed
    5 = Very High / Optimized

    Inspired by NIST AI RMF and ISO 42001 frameworks.

    Attributes:
        maturidade_dados: Data infrastructure maturity and quality (1-5)
        compliance: Regulatory compliance and governance readiness (1-5)
        auditoria: Audit trail and transparency capabilities (1-5)
        complexidade_org: Organizational complexity and stakeholder landscape (1-5)
    """
    maturidade_dados: int
    compliance: int
    auditoria: int
    complexidade_org: int

    def __post_init__(self) -> None:
        """Validate that all inputs are within the valid range of 1-5."""
        for field_name in ['maturidade_dados', 'compliance', 'auditoria', 'complexidade_org']:
            value = getattr(self, field_name)
            if not isinstance(value, int) or value < 1 or value > 5:
                raise ValueError(f"{field_name} must be an integer between 1 and 5, got {value}")


@dataclass
class PriceRange:
    """
    Represents a price range with minimum and maximum values in BRL (R$).

    Attributes:
        min_price: Minimum estimated price in Brazilian Reais
        max_price: Maximum estimated price in Brazilian Reais
    """
    min_price: float
    max_price: float

    def __post_init__(self) -> None:
        """Validate that min_price is not greater than max_price."""
        if self.min_price > self.max_price:
            raise ValueError(f"min_price ({self.min_price}) cannot be greater than max_price ({self.max_price})")

    def format_brl(self) -> str:
        """Format the price range as a Brazilian Real currency string."""
        return f"R$ {self.min_price:,.2f} - R$ {self.max_price:,.2f}"


@dataclass
class EstimationResult:
    """
    Complete estimation result containing all calculated values.

    Attributes:
        category: Classified project category (discovery, poc, or project)
        maturity_multiplier: Organizational complexity multiplier (1.0-2.5)
        price_range: Final estimated price range after applying multiplier
        project_score: Raw project classification score (for transparency)
        maturity_score: Raw maturity assessment score (for transparency)
    """
    category: ProjectCategory
    maturity_multiplier: float
    price_range: PriceRange
    project_score: float
    maturity_score: float

    def to_report(self) -> str:
        """Generate a formatted text report of the estimation."""
        return f"""
{'=' * 60}
RELATÓRIO DE ESTIMATIVA DE PREÇO - PROJETO DE IA
{'=' * 60}

CLASSIFICAÇÃO DO PROJETO:
  Categoria: {self.category.upper()}
  Score de Classificação: {self.project_score:.2f}

AVALIAÇÃO DE MATURIDADE ORGANIZACIONAL:
  Multiplicador de Complexidade: {self.maturity_multiplier:.2f}x
  Score de Maturidade: {self.maturity_score:.2f}

ESTIMATIVA FINANCEIRA:
  Faixa de Preço: {self.price_range.format_brl()}

{'=' * 60}
"""
