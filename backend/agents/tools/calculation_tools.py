"""
Ferramentas de cálculo para agents.
"""
from typing import Dict, Any
from app.models import DiscoveryRequest, Tier
from app.logic.discovery import (
    calculate_discovery_tier,
    calculate_investment_range,
    calculate_estimated_weeks
)


def get_base_calculations(request: DiscoveryRequest) -> Dict[str, Any]:
    """
    Obtém cálculos base usando lógica existente.
    
    Args:
        request: DiscoveryRequest
        
    Returns:
        Dict com cálculos base
    """
    tier = calculate_discovery_tier(request)
    min_inv, max_inv = calculate_investment_range(request)
    weeks = calculate_estimated_weeks(request)
    
    return {
        "tier": tier,
        "min_investment": min_inv,
        "max_investment": max_inv,
        "estimated_weeks": weeks
    }


def calculate_complexity_score(request: DiscoveryRequest) -> float:
    """
    Calcula score de complexidade adicional.
    
    Args:
        request: DiscoveryRequest
        
    Returns:
        Score de complexidade (0-1)
    """
    # Fatores que aumentam complexidade
    complexity_factors = []
    
    # Regulação alta
    if request.regulation_level >= 4:
        complexity_factors.append(0.2)
    
    # Empresa grande/enterprise
    if request.company_size in ["grande", "enterprise_regulada"]:
        complexity_factors.append(0.2)
    
    # Escopo amplo
    if request.scope_breadth >= 4:
        complexity_factors.append(0.15)
    
    # Maturidade baixa (mais descoberta necessária)
    if request.ai_maturity <= 2:
        complexity_factors.append(0.15)
    
    # Importância estratégica alta
    if request.strategic_importance >= 4:
        complexity_factors.append(0.1)
    
    return min(1.0, sum(complexity_factors))


def suggest_tier_adjustment(
    base_tier: Tier,
    complexity_score: float,
    request: DiscoveryRequest
) -> Dict[str, Any]:
    """
    Sugere ajuste de tier baseado em complexidade adicional.
    
    Args:
        base_tier: Tier calculado base
        complexity_score: Score de complexidade
        request: DiscoveryRequest
        
    Returns:
        Dict com sugestão de ajuste
    """
    tier_order = ["light", "standard", "enterprise"]
    current_index = tier_order.index(base_tier)
    
    adjustment = None
    reasoning = []
    
    # Se complexidade alta e tier não é enterprise, considerar upgrade
    if complexity_score >= 0.6 and base_tier != "enterprise":
        if current_index < len(tier_order) - 1:
            adjustment = tier_order[current_index + 1]
            reasoning.append(f"Complexidade alta ({complexity_score:.2f}) sugere tier {adjustment}")
    
    # Se regulação muito alta e tier é light, considerar upgrade
    if request.regulation_level >= 5 and base_tier == "light":
        if current_index < len(tier_order) - 1:
            adjustment = tier_order[current_index + 1]
            reasoning.append("Regulação muito alta requer tier superior")
    
    return {
        "suggested_tier": adjustment or base_tier,
        "base_tier": base_tier,
        "adjustment_reasoning": "; ".join(reasoning) if reasoning else "Nenhum ajuste necessário"
    }

