"""
Agent Orquestrador - Coordena todos os agents especializados.
"""
import sys
from pathlib import Path
from typing import Dict, Any

# Adiciona o diretório raiz ao path
root_dir = Path(__file__).parent.parent.parent
sys.path.insert(0, str(root_dir))
sys.path.insert(0, str(root_dir / "backend"))

from app.models import DiscoveryRequest, Tier
from app.logic.discovery import generate_justification
from agents.analysis_agent import analyze_request
from agents.calculation_agent import calculate_with_reasoning
from agents.proposal_agent import generate_proposal


def orchestrate_discovery_proposal(request: DiscoveryRequest) -> Dict[str, Any]:
    """
    Orquestra a geração completa de proposta Discovery usando agents especializados.
    
    Fluxo:
    1. Análise inicial (Analysis Agent)
    2. Cálculos (Calculation Agent)
    3. Geração de proposta (Proposal Agent com sub-agents)
    4. Consolidação final
    
    Args:
        request: DiscoveryRequest com todos os parâmetros
        
    Returns:
        Dict com todos os resultados da proposta agentic
    """
    # Fase 1: Análise inicial
    analysis_insights, validation_suggestions = analyze_request(request)
    
    # Fase 2: Cálculos com raciocínio
    calculations, calculation_reasoning = calculate_with_reasoning(request, analysis_insights)
    
    tier = calculations["tier"]
    min_investment = calculations["min_investment"]
    max_investment = calculations["max_investment"]
    estimated_weeks = calculations["estimated_weeks"]
    
    # Gerar justificativa (usando função existente para compatibilidade)
    justification = generate_justification(
        request, tier, min_investment, max_investment, estimated_weeks
    )
    
    # Fase 3: Geração de proposta
    proposal_text = generate_proposal(
        request,
        tier,
        min_investment,
        max_investment,
        estimated_weeks,
        analysis_insights
    )
    
    # Fase 4: Consolidação final
    return {
        "tier": tier,
        "min_investment": min_investment,
        "max_investment": max_investment,
        "estimated_weeks": estimated_weeks,
        "justification": justification,
        "proposal_text": proposal_text,
        "analysis_insights": analysis_insights,
        "validation_suggestions": validation_suggestions,
        "calculation_reasoning": calculation_reasoning
    }

