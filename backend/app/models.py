from pydantic import BaseModel, Field
from typing import Literal


CompanySize = Literal["pequena", "media", "grande", "enterprise_regulada"]
Tier = Literal["light", "standard", "enterprise"]


class DiscoveryRequest(BaseModel):
    """Request model for Discovery proposal generation."""
    
    client_name: str = Field(..., description="Nome do cliente")
    client_segment: str = Field(..., description="Segmento do cliente")
    company_size: CompanySize = Field(..., description="Tamanho da empresa")
    regulation_level: int = Field(..., ge=1, le=5, description="Nível de regulação (1-5)")
    strategic_importance: int = Field(..., ge=1, le=5, description="Importância estratégica (1-5)")
    scope_breadth: int = Field(..., ge=1, le=5, description="Amplitude do escopo (1-5)")
    urgency: int = Field(..., ge=1, le=5, description="Urgência (1-5)")
    ai_maturity: int = Field(..., ge=1, le=5, description="Maturidade em IA (1-5)")
    initial_idea: str = Field(..., description="Ideia inicial do projeto")
    contact_person: str = Field(..., description="Pessoa de contato")
    contact_role: str = Field(..., description="Cargo da pessoa de contato")

    class Config:
        json_schema_extra = {
            "example": {
                "client_name": "Empresa XYZ",
                "client_segment": "Varejo",
                "company_size": "media",
                "regulation_level": 3,
                "strategic_importance": 4,
                "scope_breadth": 3,
                "urgency": 2,
                "ai_maturity": 2,
                "initial_idea": "Sistema de recomendação para e-commerce",
                "contact_person": "João Silva",
                "contact_role": "CTO"
            }
        }


class DiscoveryResponse(BaseModel):
    """Response model for Discovery proposal."""
    
    tier: Tier = Field(..., description="Tier do projeto (light/standard/enterprise)")
    min_investment: float = Field(..., description="Investimento mínimo em R$")
    max_investment: float = Field(..., description="Investimento máximo em R$")
    estimated_weeks: int = Field(..., description="Semanas estimadas")
    justification: str = Field(..., description="Justificativa do cálculo")
    proposal_text: str = Field(..., description="Texto completo da proposta em markdown")

    class Config:
        json_schema_extra = {
            "example": {
                "tier": "standard",
                "min_investment": 15000.0,
                "max_investment": 40000.0,
                "estimated_weeks": 4,
                "justification": "Projeto classificado como Standard devido a...",
                "proposal_text": "# Proposta Comercial\n\n..."
            }
        }


class AgenticDiscoveryResponse(BaseModel):
    """Response model for Agentic Discovery proposal with extended insights."""
    
    tier: Tier = Field(..., description="Tier do projeto (light/standard/enterprise)")
    min_investment: float = Field(..., description="Investimento mínimo em R$")
    max_investment: float = Field(..., description="Investimento máximo em R$")
    estimated_weeks: int = Field(..., description="Semanas estimadas")
    justification: str = Field(..., description="Justificativa do cálculo")
    proposal_text: str = Field(..., description="Texto completo da proposta em markdown")
    
    # Campos adicionais da versão agentic
    analysis_insights: str = Field(..., description="Insights gerados pela análise inteligente")
    validation_suggestions: str = Field(default="", description="Sugestões de refinamento dos parâmetros")
    calculation_reasoning: str = Field(..., description="Raciocínio detalhado por trás dos cálculos")

    class Config:
        json_schema_extra = {
            "example": {
                "tier": "standard",
                "min_investment": 15000.0,
                "max_investment": 40000.0,
                "estimated_weeks": 4,
                "justification": "Projeto classificado como Standard devido a...",
                "proposal_text": "# Proposta Comercial\n\n...",
                "analysis_insights": "Análise identificou padrões interessantes...",
                "validation_suggestions": "Sugestão: considerar aumentar urgência...",
                "calculation_reasoning": "O cálculo considerou fatores adicionais..."
            }
        }
