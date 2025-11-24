from typing import Tuple
from src.models import ProjectInput, ProjectCategory


def classify_project(project_input: ProjectInput) -> Tuple[ProjectCategory, float]:
    """
    Classify a project into one of three categories based on its characteristics.

    Uses a weighted scoring system that considers:
    - Impact: 30% weight (most important factor)
    - Clarity: 25% weight (affects project definition)
    - Scope: 25% weight (affects complexity)
    - Urgency: 20% weight (affects approach)

    Scoring boundaries:
    - Discovery: score <= 1.7 (low maturity, exploratory phase)
    - PoC: 1.7 < score <= 2.4 (medium maturity, validation phase)
    - Project: score > 2.4 (high maturity, execution phase)

    Args:
        project_input: ProjectInput dataclass with all classification dimensions

    Returns:
        Tuple containing:
        - ProjectCategory: The classified category
        - float: The raw weighted score for transparency

    Examples:
        >>> input_data = ProjectInput(impacto=1, clareza=1, escopo=1, urgencia=1)
        >>> category, score = classify_project(input_data)
        >>> category
        'discovery'

        >>> input_data = ProjectInput(impacto=3, clareza=3, escopo=3, urgencia=3)
        >>> category, score = classify_project(input_data)
        >>> category
        'project'
    """
    weights = {
        'impacto': 0.30,
        'clareza': 0.25,
        'escopo': 0.25,
        'urgencia': 0.20
    }

    weighted_score = (
        project_input.impacto * weights['impacto'] +
        project_input.clareza * weights['clareza'] +
        project_input.escopo * weights['escopo'] +
        project_input.urgencia * weights['urgencia']
    )

    if weighted_score <= 1.7:
        category: ProjectCategory = "discovery"
    elif weighted_score <= 2.4:
        category = "poc"
    else:
        category = "project"

    return category, weighted_score


def get_category_description(category: ProjectCategory) -> str:
    """
    Get a human-readable description of a project category.

    Args:
        category: The project category

    Returns:
        A descriptive string explaining the category
    """
    descriptions = {
        "discovery": "Fase de Descoberta - Exploração inicial, definição de requisitos e viabilidade",
        "poc": "Prova de Conceito (PoC) - Validação técnica e demonstração de valor",
        "project": "Projeto Completo - Implementação, deploy e operacionalização"
    }
    return descriptions.get(category, "Categoria desconhecida")
