from typing import Dict, Tuple
from src.models import ProjectCategory, PriceRange


BASE_PRICES: Dict[ProjectCategory, Tuple[float, float]] = {
    "discovery": (5_000.0, 20_000.0),
    "poc": (15_000.0, 60_000.0),
    "project": (50_000.0, 250_000.0)
}


def estimate_project_price(
    category: ProjectCategory,
    multiplier: float
) -> PriceRange:
    """
    Calculate the final project price range by applying the maturity multiplier.

    Base price ranges (before multiplier):
    - Discovery: R$ 5,000 - R$ 20,000
      Exploratory work, requirements gathering, feasibility studies
    - PoC: R$ 15,000 - R$ 60,000
      Technical validation, prototype development, value demonstration
    - Project: R$ 50,000 - R$ 250,000
      Full implementation, deployment, operationalization, maintenance

    The maturity multiplier (1.0-2.5) adjusts these base prices to account for:
    - Organizational complexity and coordination overhead
    - Compliance and regulatory requirements
    - Data infrastructure maturity
    - Audit and transparency needs

    Args:
        category: The classified project category
        multiplier: The organizational complexity multiplier (1.0-2.5)

    Returns:
        PriceRange: The adjusted price range with min and max values

    Raises:
        ValueError: If multiplier is outside the valid range (1.0-2.5)
        KeyError: If category is not recognized

    Examples:
        >>> estimate_project_price("discovery", 1.0)
        PriceRange(min_price=5000.0, max_price=20000.0)

        >>> estimate_project_price("poc", 2.0)
        PriceRange(min_price=30000.0, max_price=120000.0)

        >>> estimate_project_price("project", 1.5)
        PriceRange(min_price=75000.0, max_price=375000.0)
    """
    if multiplier < 1.0 or multiplier > 2.5:
        raise ValueError(
            f"Multiplier must be between 1.0 and 2.5, got {multiplier}"
        )

    if category not in BASE_PRICES:
        raise KeyError(
            f"Unknown category '{category}'. Valid categories: {list(BASE_PRICES.keys())}"
        )

    base_min, base_max = BASE_PRICES[category]

    adjusted_min = round(base_min * multiplier, 2)
    adjusted_max = round(base_max * multiplier, 2)

    return PriceRange(min_price=adjusted_min, max_price=adjusted_max)


def get_base_price_range(category: ProjectCategory) -> PriceRange:
    """
    Get the base (unmultiplied) price range for a given category.

    Useful for showing the baseline before organizational complexity adjustments.

    Args:
        category: The project category

    Returns:
        PriceRange: The base price range without multiplier

    Raises:
        KeyError: If category is not recognized
    """
    if category not in BASE_PRICES:
        raise KeyError(
            f"Unknown category '{category}'. Valid categories: {list(BASE_PRICES.keys())}"
        )

    base_min, base_max = BASE_PRICES[category]
    return PriceRange(min_price=base_min, max_price=base_max)


def calculate_adjustment_percentage(multiplier: float) -> float:
    """
    Calculate the percentage adjustment from base prices.

    Args:
        multiplier: The organizational complexity multiplier

    Returns:
        Percentage increase (e.g., 1.5 multiplier returns 50.0 for 50% increase)
    """
    return round((multiplier - 1.0) * 100, 1)


def get_pricing_explanation(
    category: ProjectCategory,
    multiplier: float
) -> str:
    """
    Generate a detailed explanation of the pricing calculation.

    Args:
        category: The project category
        multiplier: The organizational complexity multiplier

    Returns:
        A formatted string explaining the pricing breakdown
    """
    base_range = get_base_price_range(category)
    final_range = estimate_project_price(category, multiplier)
    adjustment = calculate_adjustment_percentage(multiplier)

    explanation = f"""
Explicação de Precificação:

Categoria: {category.upper()}
Faixa Base: {base_range.format_brl()}

Multiplicador de Complexidade: {multiplier:.2f}x
Ajuste Percentual: +{adjustment:.1f}%

Faixa Final: {final_range.format_brl()}

O multiplicador reflete a complexidade organizacional,
incluindo requisitos de governança, compliance e infraestrutura.
"""
    return explanation
