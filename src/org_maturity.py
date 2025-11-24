from typing import Tuple
from src.models import MaturityInput


def calculate_maturity_multiplier(maturity_input: MaturityInput) -> Tuple[float, float]:
    """
    Calculate organizational complexity multiplier based on maturity assessment.

    This function implements a scoring system inspired by:
    - NIST AI Risk Management Framework (AI RMF)
    - ISO/IEC 42001 (AI Management System)

    The multiplier reflects the additional effort required for:
    - Governance and compliance requirements
    - Data infrastructure complexity
    - Audit and transparency needs
    - Organizational coordination overhead

    Weights (reflecting relative impact on project complexity):
    - Data Maturity: 30% (foundation for AI systems)
    - Compliance: 30% (regulatory requirements)
    - Audit: 20% (transparency and explainability)
    - Organizational Complexity: 20% (stakeholder coordination)

    Multiplier ranges:
    - 1.0-1.3: Low complexity (startup/small org, minimal governance)
    - 1.3-1.7: Low-medium complexity (growing org, basic governance)
    - 1.7-2.0: Medium complexity (established org, structured governance)
    - 2.0-2.3: Medium-high complexity (large org, strict governance)
    - 2.3-2.5: High complexity (enterprise/regulated, comprehensive governance)

    Args:
        maturity_input: MaturityInput dataclass with all maturity dimensions

    Returns:
        Tuple containing:
        - float: The calculated multiplier (1.0-2.5)
        - float: The raw weighted score for transparency (1.0-5.0)

    Examples:
        >>> input_data = MaturityInput(maturidade_dados=1, compliance=1, auditoria=1, complexidade_org=1)
        >>> multiplier, score = calculate_maturity_multiplier(input_data)
        >>> 1.0 <= multiplier <= 1.3
        True

        >>> input_data = MaturityInput(maturidade_dados=5, compliance=5, auditoria=5, complexidade_org=5)
        >>> multiplier, score = calculate_maturity_multiplier(input_data)
        >>> 2.3 <= multiplier <= 2.5
        True
    """
    weights = {
        'maturidade_dados': 0.30,
        'compliance': 0.30,
        'auditoria': 0.20,
        'complexidade_org': 0.20
    }

    weighted_score = (
        maturity_input.maturidade_dados * weights['maturidade_dados'] +
        maturity_input.compliance * weights['compliance'] +
        maturity_input.auditoria * weights['auditoria'] +
        maturity_input.complexidade_org * weights['complexidade_org']
    )

    multiplier = _map_score_to_multiplier(weighted_score)

    return multiplier, weighted_score


def _map_score_to_multiplier(score: float) -> float:
    """
    Map a weighted maturity score (1.0-5.0) to a complexity multiplier (1.0-2.5).

    Uses a linear scaling with slight curve adjustments at boundaries to
    better reflect real-world complexity increases.

    Args:
        score: Weighted maturity score between 1.0 and 5.0

    Returns:
        Complexity multiplier between 1.0 and 2.5
    """
    if score < 1.0:
        score = 1.0
    elif score > 5.0:
        score = 5.0

    multiplier = 1.0 + ((score - 1.0) / 4.0) * 1.5

    return round(multiplier, 2)


def get_maturity_level_description(multiplier: float) -> str:
    """
    Get a human-readable description of the maturity level based on multiplier.

    Args:
        multiplier: The calculated multiplier value

    Returns:
        A descriptive string explaining the complexity level
    """
    if multiplier < 1.3:
        return "Baixa Complexidade - Organização ágil com governança mínima"
    elif multiplier < 1.7:
        return "Complexidade Média-Baixa - Organização em crescimento com governança básica"
    elif multiplier < 2.0:
        return "Complexidade Média - Organização estabelecida com governança estruturada"
    elif multiplier < 2.3:
        return "Complexidade Média-Alta - Grande organização com governança rigorosa"
    else:
        return "Alta Complexidade - Enterprise/Regulado com governança abrangente"


def get_recommendation(maturity_input: MaturityInput) -> str:
    """
    Generate recommendations based on maturity assessment scores.

    Args:
        maturity_input: The maturity input data

    Returns:
        A string with specific recommendations for improvement
    """
    recommendations = []

    if maturity_input.maturidade_dados < 3:
        recommendations.append(
            "- Investir em infraestrutura de dados e processos de qualidade"
        )

    if maturity_input.compliance < 3:
        recommendations.append(
            "- Estabelecer framework de compliance e políticas de governança"
        )

    if maturity_input.auditoria < 3:
        recommendations.append(
            "- Implementar trilhas de auditoria e mecanismos de transparência"
        )

    if maturity_input.complexidade_org > 3:
        recommendations.append(
            "- Considerar estratégias de simplificação e alinhamento organizacional"
        )

    if not recommendations:
        return "Organização demonstra boa maturidade em processos de IA."

    return "Recomendações:\n" + "\n".join(recommendations)
