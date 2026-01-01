"""
Scope Agent - Gera seção de escopo e entregáveis da proposta.
"""
import os
import sys
from pathlib import Path
from typing import Dict

# Adiciona o diretório raiz ao path
root_dir = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(root_dir))
sys.path.insert(0, str(root_dir / "backend"))

try:
    from langchain_google_genai import ChatGoogleGenerativeAI
    from langchain.prompts import SystemMessagePromptTemplate, HumanMessagePromptTemplate
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False

from agents.prompts.proposal_prompts import PROPOSAL_SYSTEM_PROMPT, get_scope_prompt
from agents.tools.knowledge_tools import get_discovery_best_practices


def generate_scope_section(request_data: Dict, tier: str, estimated_weeks: int) -> str:
    """
    Gera seção de escopo e entregáveis.
    
    Args:
        request_data: Dados do request
        tier: Tier do projeto
        estimated_weeks: Semanas estimadas
        
    Returns:
        Texto da seção em markdown
    """
    if not LANGCHAIN_AVAILABLE:
        return _generate_basic_scope(request_data, tier, estimated_weeks)
    
    api_key = os.getenv("GOOGLE_GEMINI_API_KEY")
    if not api_key:
        return _generate_basic_scope(request_data, tier, estimated_weeks)
    
    try:
        llm = ChatGoogleGenerativeAI(
            model="gemini-pro",
            google_api_key=api_key,
            temperature=0.7
        )
        
        prompt = get_scope_prompt(request_data, tier, estimated_weeks)
        
        messages = [
            SystemMessagePromptTemplate.from_template(PROPOSAL_SYSTEM_PROMPT).format(),
            HumanMessagePromptTemplate.from_template(prompt).format()
        ]
        
        response = llm.invoke(messages)
        return response.content if hasattr(response, 'content') else str(response)
        
    except Exception as e:
        print(f"Erro ao gerar escopo com LLM: {e}")
        return _generate_basic_scope(request_data, tier, estimated_weeks)


def _generate_basic_scope(request_data: Dict, tier: str, estimated_weeks: int) -> str:
    """Gera escopo básico sem LLM."""
    practices = get_discovery_best_practices()
    
    scope_items = [
        "**Análise de Contexto Organizacional**: Compreensão da estrutura, processos e cultura organizacional",
        "**Mapeamento de Necessidades de Negócio**: Identificação e priorização de oportunidades de valor",
        "**Avaliação de Viabilidade Técnica**: Análise de infraestrutura, dados disponíveis e requisitos técnicos",
        "**Definição de Requisitos**: Especificação detalhada de funcionalidades, integrações e entregas esperadas",
        "**Análise de Riscos e Oportunidades**: Identificação de riscos técnicos, organizacionais e de negócio",
        "**Recomendações Estratégicas**: Proposta de arquitetura, tecnologias e abordagem recomendada"
    ]
    
    deliverables = [
        "**Documento de Análise de Contexto** - Mapeamento organizacional e de stakeholders",
        "**Documento de Requisitos Funcionais e Não-Funcionais** - Especificação detalhada",
        "**Análise de Viabilidade Técnica** - Avaliação de infraestrutura e dados",
        "**Roadmap e Recomendações** - Proposta de arquitetura e abordagem técnica",
        "**Apresentação Executiva** - Resumo executivo dos principais achados"
    ]
    
    return f"""## 2. Escopo da Fase 0 – Discovery

A Fase 0 – Discovery compreende um conjunto estruturado de atividades de análise, pesquisa e definição, com foco em:

{chr(10).join(f"- {item}" for item in scope_items)}

## 3. Entregáveis Detalhados

Ao final da Fase 0 – Discovery, serão entregues:

{chr(10).join(f"{i+1}. {item}" for i, item in enumerate(deliverables))}
"""

