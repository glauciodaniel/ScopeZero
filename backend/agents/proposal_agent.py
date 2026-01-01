"""
Proposal Agent - Coordenador de geração de proposta comercial.
"""
import os
import sys
from pathlib import Path
from typing import Dict

# Adiciona o diretório raiz ao path
root_dir = Path(__file__).parent.parent.parent
sys.path.insert(0, str(root_dir))
sys.path.insert(0, str(root_dir / "backend"))

try:
    from langchain_google_genai import ChatGoogleGenerativeAI
    from langchain.prompts import SystemMessagePromptTemplate, HumanMessagePromptTemplate
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False

from app.models import DiscoveryRequest, Tier
from agents.proposal_specialists.context_agent import generate_context_section
from agents.proposal_specialists.scope_agent import generate_scope_section
from agents.proposal_specialists.methodology_agent import generate_methodology_section
from agents.proposal_specialists.timeline_agent import generate_timeline_section
from agents.prompts.proposal_prompts import PROPOSAL_SYSTEM_PROMPT, get_full_proposal_prompt


def generate_proposal(
    request: DiscoveryRequest,
    tier: Tier,
    min_investment: float,
    max_investment: float,
    estimated_weeks: int,
    analysis_insights: str
) -> str:
    """
    Gera proposta comercial completa coordenando sub-agents especializados.
    
    Args:
        request: DiscoveryRequest
        tier: Tier calculado
        min_investment: Investimento mínimo
        max_investment: Investimento máximo
        estimated_weeks: Semanas estimadas
        analysis_insights: Insights da análise
        
    Returns:
        Texto completo da proposta em markdown
    """
    # Preparar dados do request
    request_data = {
        "client_name": request.client_name,
        "client_segment": request.client_segment,
        "company_size": request.company_size,
        "regulation_level": request.regulation_level,
        "strategic_importance": request.strategic_importance,
        "scope_breadth": request.scope_breadth,
        "urgency": request.urgency,
        "ai_maturity": request.ai_maturity,
        "initial_idea": request.initial_idea,
        "contact_person": request.contact_person,
        "contact_role": request.contact_role
    }
    
    # Gerar seções usando sub-agents especializados
    context_section = generate_context_section(request_data, tier, analysis_insights)
    scope_section = generate_scope_section(request_data, tier, estimated_weeks)
    methodology_section = generate_methodology_section(request_data, tier, request.company_size)
    timeline_section = generate_timeline_section(request_data, estimated_weeks, tier)
    
    # Seções adicionais (podem ser geradas por sub-agents ou templates)
    investment_section = _generate_investment_section(
        request_data, tier, min_investment, max_investment
    )
    assumptions_section = _generate_assumptions_section()
    next_steps_section = _generate_next_steps_section(request_data)
    
    # Consolidar seções
    sections = {
        "context": context_section,
        "scope": scope_section,
        "methodology": methodology_section,
        "timeline": timeline_section,
        "investment": investment_section,
        "assumptions": assumptions_section,
        "next_steps": next_steps_section
    }
    
    # Consolidar proposta completa
    if LANGCHAIN_AVAILABLE:
        api_key = os.getenv("GOOGLE_GEMINI_API_KEY")
        if api_key:
            try:
                return _consolidate_with_llm(request_data, tier, min_investment, max_investment, estimated_weeks, sections)
            except Exception as e:
                print(f"Erro ao consolidar proposta com LLM: {e}")
    
    # Fallback: consolidar manualmente
    return _consolidate_manually(request_data, tier, sections)


def _consolidate_with_llm(
    request_data: Dict,
    tier: str,
    min_investment: float,
    max_investment: float,
    estimated_weeks: int,
    sections: Dict[str, str]
) -> str:
    """Consolida proposta usando LLM."""
    llm = ChatGoogleGenerativeAI(
        model="gemini-pro",
        google_api_key=os.getenv("GOOGLE_GEMINI_API_KEY"),
        temperature=0.7
    )
    
    sections_text = "\n\n".join([f"**{key.upper()}:**\n{value}" for key, value in sections.items()])
    
    prompt = get_full_proposal_prompt(
        request_data, tier, min_investment, max_investment, estimated_weeks, sections_text
    )
    
    messages = [
        SystemMessagePromptTemplate.from_template(PROPOSAL_SYSTEM_PROMPT).format(),
        HumanMessagePromptTemplate.from_template(prompt).format()
    ]
    
    response = llm.invoke(messages)
    return response.content if hasattr(response, 'content') else str(response)


def _consolidate_manually(request_data: Dict, tier: str, sections: Dict[str, str]) -> str:
    """Consolida proposta manualmente."""
    tier_names = {
        "light": "Light",
        "standard": "Standard",
        "enterprise": "Enterprise"
    }
    
    proposal = f"""# Proposta Comercial - Fase 0: Discovery

## Projeto de Inteligência Artificial para {request_data.get('client_name', 'N/A')}

---

{sections.get('context', '')}

---

{sections.get('scope', '')}

---

{sections.get('methodology', '')}

---

{sections.get('timeline', '')}

---

{sections.get('investment', '')}

---

{sections.get('assumptions', '')}

---

{sections.get('next_steps', '')}

---

**Contato para Dúvidas:**
{request_data.get('contact_person', 'N/A')} - {request_data.get('contact_role', 'N/A')}

---

*Esta proposta é válida por 30 dias a partir da data de emissão.*
"""
    
    return proposal


def _generate_investment_section(request_data: Dict, tier: str, min_inv: float, max_inv: float) -> str:
    """Gera seção de investimento."""
    tier_names = {
        "light": "Light",
        "standard": "Standard",
        "enterprise": "Enterprise"
    }
    
    return f"""## 6. Faixa de Investimento

O investimento estimado para a Fase 0 – Discovery está na faixa de:

**R$ {min_inv:,.2f} - R$ {max_inv:,.2f}**

Esta faixa considera:
- Complexidade do projeto (Tier: {tier_names.get(tier, tier)})
- Tamanho e estrutura organizacional
- Nível de regulação e compliance
- Escopo e amplitude do projeto
- Urgência e prazos

*Valores podem ser ajustados conforme escopo final definido em conjunto.*
"""


def _generate_assumptions_section() -> str:
    """Gera seção de premissas e limitações."""
    return """## 7. Premissas e Limitações

**Premissas:**
- Disponibilidade de stakeholders-chave para participação em workshops e entrevistas
- Acesso a documentação, sistemas e dados necessários para análise
- Ambiente colaborativo e de transparência para discussão de desafios e oportunidades

**Limitações:**
- A Fase 0 – Discovery não inclui desenvolvimento ou implementação de soluções
- Estimativas de esforço e investimento para fases seguintes são preliminares
- Escopo pode ser refinado durante a execução da Discovery
"""


def _generate_next_steps_section(request_data: Dict) -> str:
    """Gera seção de próximos passos."""
    return """## 8. Próximos Passos

Após a conclusão da Fase 0 – Discovery, os próximos passos serão:

1. **Revisão e Aprovação**: Revisão dos entregáveis e aprovação para próxima fase
2. **Definição de Escopo**: Refinamento do escopo para PoC ou Projeto Completo
3. **Planejamento Detalhado**: Elaboração de plano de trabalho detalhado para próxima fase
4. **Kick-off da Próxima Fase**: Início da execução conforme roadmap definido
"""

