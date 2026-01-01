"""
Context Agent - Gera seção de contexto e objetivo da proposta.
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

from agents.prompts.proposal_prompts import PROPOSAL_SYSTEM_PROMPT, get_context_prompt


def generate_context_section(request_data: Dict, tier: str, analysis_insights: str) -> str:
    """
    Gera seção de contexto e objetivo.
    
    Args:
        request_data: Dados do request
        tier: Tier do projeto
        analysis_insights: Insights da análise
        
    Returns:
        Texto da seção em markdown
    """
    if not LANGCHAIN_AVAILABLE:
        return _generate_basic_context(request_data, tier)
    
    api_key = os.getenv("GOOGLE_GEMINI_API_KEY")
    if not api_key:
        return _generate_basic_context(request_data, tier)
    
    try:
        llm = ChatGoogleGenerativeAI(
            model="gemini-pro",
            google_api_key=api_key,
            temperature=0.7
        )
        
        prompt = get_context_prompt(request_data, tier, analysis_insights)
        
        messages = [
            SystemMessagePromptTemplate.from_template(PROPOSAL_SYSTEM_PROMPT).format(),
            HumanMessagePromptTemplate.from_template(prompt).format()
        ]
        
        response = llm.invoke(messages)
        return response.content if hasattr(response, 'content') else str(response)
        
    except Exception as e:
        print(f"Erro ao gerar contexto com LLM: {e}")
        return _generate_basic_context(request_data, tier)


def _generate_basic_context(request_data: Dict, tier: str) -> str:
    """Gera contexto básico sem LLM."""
    return f"""## 1. Contexto e Objetivo

A presente proposta tem como objetivo apresentar o escopo, metodologia e investimento para a execução da **Fase 0 – Discovery** de um projeto de Inteligência Artificial para {request_data.get('client_name', 'N/A')}, empresa do segmento de {request_data.get('client_segment', 'N/A')}.

A Fase 0 – Discovery é fundamental para garantir o sucesso do projeto, permitindo uma compreensão profunda do contexto organizacional, necessidades de negócio, viabilidade técnica e definição clara dos requisitos antes da implementação.

**Objetivo Principal:**
{request_data.get('initial_idea', 'N/A')}
"""

