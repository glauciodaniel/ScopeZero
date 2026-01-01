"""
Router para versão agentic da API de Discovery.
"""
import sys
from pathlib import Path
from fastapi import APIRouter, HTTPException

# Adiciona o diretório raiz ao path
root_dir = Path(__file__).parent.parent.parent
sys.path.insert(0, str(root_dir))
sys.path.insert(0, str(root_dir / "backend"))

from app.models import DiscoveryRequest, AgenticDiscoveryResponse
from agents.orchestrator import orchestrate_discovery_proposal

router = APIRouter(prefix="/proposal", tags=["agentic"])


@router.post("/discovery/agentic", response_model=AgenticDiscoveryResponse)
async def generate_agentic_discovery_proposal(request: DiscoveryRequest) -> AgenticDiscoveryResponse:
    """
    Gera uma proposta comercial completa para Fase 0 - Discovery usando arquitetura agentic.
    
    Esta versão utiliza agents especializados coordenados por um orquestrador para:
    - Análise inteligente e validação de inputs
    - Cálculos com raciocínio explicável
    - Geração de proposta com múltiplos agents especializados
    
    Args:
        request: DiscoveryRequest com todos os parâmetros do projeto
        
    Returns:
        AgenticDiscoveryResponse com tier, investimento, prazo, justificativa, 
        texto da proposta e campos adicionais (insights, sugestões, raciocínio)
        
    Raises:
        HTTPException: Em caso de erro no processamento
    """
    try:
        result = orchestrate_discovery_proposal(request)
        
        return AgenticDiscoveryResponse(
            tier=result["tier"],
            min_investment=result["min_investment"],
            max_investment=result["max_investment"],
            estimated_weeks=result["estimated_weeks"],
            justification=result["justification"],
            proposal_text=result["proposal_text"],
            analysis_insights=result["analysis_insights"],
            validation_suggestions=result["validation_suggestions"],
            calculation_reasoning=result["calculation_reasoning"]
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao gerar proposta agentic: {str(e)}"
        )

