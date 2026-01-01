"""
FastAPI application for Discovery proposal generation.
"""
import sys
import os
from pathlib import Path

# Adiciona o diretório raiz ao path
root_dir = Path(__file__).parent.parent.parent
sys.path.insert(0, str(root_dir))
sys.path.insert(0, str(root_dir / "backend"))

# Carregar variáveis de ambiente do .env
try:
    from dotenv import load_dotenv
    env_path = root_dir / ".env"
    if env_path.exists():
        load_dotenv(env_path)
except ImportError:
    pass  # python-dotenv não instalado, usar variáveis de ambiente do sistema

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.models import DiscoveryRequest, DiscoveryResponse
from app.logic.discovery import (
    calculate_discovery_tier,
    calculate_investment_range,
    calculate_estimated_weeks,
    generate_justification
)
from utils.proposal_generator import generate_proposal_text
from app.routers import agentic, email

app = FastAPI(
    title="ScopeZero - Discovery Proposal API",
    description="API para geração de propostas comerciais de Discovery (Fase 0)",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especificar origens permitidas
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(agentic.router)
app.include_router(email.router)


@app.get("/")
async def root():
    """Endpoint raiz."""
    return {
        "message": "ScopeZero Discovery Proposal API",
        "version": "1.0.0",
        "endpoints": {
            "POST /proposal/discovery": "Gera proposta comercial de Discovery (versão padrão)",
            "POST /proposal/discovery/agentic": "Gera proposta comercial de Discovery (versão agentic com agents especializados)",
            "POST /proposal/send-email": "Envia proposta comercial por e-mail"
        }
    }


@app.get("/health")
async def health():
    """Endpoint de health check."""
    return {"status": "healthy"}


@app.post("/proposal/discovery", response_model=DiscoveryResponse)
async def generate_discovery_proposal(request: DiscoveryRequest) -> DiscoveryResponse:
    """
    Gera uma proposta comercial completa para Fase 0 - Discovery.
    
    Args:
        request: DiscoveryRequest com todos os parâmetros do projeto
        
    Returns:
        DiscoveryResponse com tier, investimento, prazo, justificativa e texto da proposta
        
    Raises:
        HTTPException: Em caso de erro no processamento
    """
    try:
        # Calcular tier
        tier = calculate_discovery_tier(request)
        
        # Calcular faixa de investimento
        min_investment, max_investment = calculate_investment_range(request)
        
        # Calcular semanas estimadas
        estimated_weeks = calculate_estimated_weeks(request)
        
        # Gerar justificativa
        justification = generate_justification(
            request, tier, min_investment, max_investment, estimated_weeks
        )
        
        # Gerar texto completo da proposta
        proposal_text = generate_proposal_text(
            request, tier, min_investment, max_investment, estimated_weeks
        )
        
        return DiscoveryResponse(
            tier=tier,
            min_investment=min_investment,
            max_investment=max_investment,
            estimated_weeks=estimated_weeks,
            justification=justification,
            proposal_text=proposal_text
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao gerar proposta: {str(e)}"
        )
