"""
Methodology Agent - Gera seção de metodologia da proposta.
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

from agents.prompts.proposal_prompts import PROPOSAL_SYSTEM_PROMPT, get_methodology_prompt
from agents.tools.knowledge_tools import get_discovery_best_practices


def generate_methodology_section(request_data: Dict, tier: str, company_size: str) -> str:
    """
    Gera seção de metodologia.
    
    Args:
        request_data: Dados do request
        tier: Tier do projeto
        company_size: Tamanho da empresa
        
    Returns:
        Texto da seção em markdown
    """
    if not LANGCHAIN_AVAILABLE:
        return _generate_basic_methodology(request_data, tier, company_size)
    
    api_key = os.getenv("GOOGLE_GEMINI_API_KEY")
    if not api_key:
        return _generate_basic_methodology(request_data, tier, company_size)
    
    try:
        llm = ChatGoogleGenerativeAI(
            model="gemini-pro",
            google_api_key=api_key,
            temperature=0.7
        )
        
        prompt = get_methodology_prompt(request_data, tier, company_size)
        
        messages = [
            SystemMessagePromptTemplate.from_template(PROPOSAL_SYSTEM_PROMPT).format(),
            HumanMessagePromptTemplate.from_template(prompt).format()
        ]
        
        response = llm.invoke(messages)
        return response.content if hasattr(response, 'content') else str(response)
        
    except Exception as e:
        print(f"Erro ao gerar metodologia com LLM: {e}")
        return _generate_basic_methodology(request_data, tier, company_size)


def _generate_basic_methodology(request_data: Dict, tier: str, company_size: str) -> str:
    """Gera metodologia básica sem LLM."""
    practices = get_discovery_best_practices()
    
    methodology_items = [
        "**Workshops de Descoberta**: Sessões colaborativas com stakeholders-chave",
        "**Entrevistas Estruturadas**: Conversas individuais com diferentes perfis da organização",
        "**Análise de Documentação**: Revisão de documentos, processos e sistemas existentes",
        "**Análise de Dados**: Avaliação de qualidade, disponibilidade e adequação dos dados",
        "**Pesquisa e Benchmarking**: Análise de soluções similares e melhores práticas do mercado",
        "**Revisões e Validações**: Sessões de validação com stakeholders para garantir alinhamento"
    ]
    
    return f"""## 4. Metodologia de Trabalho

A Fase 0 – Discovery será conduzida através de uma metodologia estruturada, incluindo:

{chr(10).join(f"- {item}" for item in methodology_items)}

A metodologia será adaptada ao perfil da organização ({company_size}) e ao tier do projeto ({tier}), garantindo eficiência e adequação ao contexto específico.
"""

