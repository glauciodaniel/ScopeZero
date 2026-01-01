"""
Timeline Agent - Gera seção de cronograma da proposta.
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

from agents.prompts.proposal_prompts import PROPOSAL_SYSTEM_PROMPT, get_timeline_prompt


def generate_timeline_section(request_data: Dict, estimated_weeks: int, tier: str) -> str:
    """
    Gera seção de cronograma.
    
    Args:
        request_data: Dados do request
        estimated_weeks: Semanas estimadas
        tier: Tier do projeto
        
    Returns:
        Texto da seção em markdown
    """
    if not LANGCHAIN_AVAILABLE:
        return _generate_basic_timeline(request_data, estimated_weeks, tier)
    
    api_key = os.getenv("GOOGLE_GEMINI_API_KEY")
    if not api_key:
        return _generate_basic_timeline(request_data, estimated_weeks, tier)
    
    try:
        llm = ChatGoogleGenerativeAI(
            model="gemini-pro",
            google_api_key=api_key,
            temperature=0.7
        )
        
        prompt = get_timeline_prompt(request_data, estimated_weeks, tier)
        
        messages = [
            SystemMessagePromptTemplate.from_template(PROPOSAL_SYSTEM_PROMPT).format(),
            HumanMessagePromptTemplate.from_template(prompt).format()
        ]
        
        response = llm.invoke(messages)
        return response.content if hasattr(response, 'content') else str(response)
        
    except Exception as e:
        print(f"Erro ao gerar cronograma com LLM: {e}")
        return _generate_basic_timeline(request_data, estimated_weeks, tier)


def _generate_basic_timeline(request_data: Dict, estimated_weeks: int, tier: str) -> str:
    """Gera cronograma básico sem LLM."""
    weeks = estimated_weeks
    
    timeline_items = []
    if weeks >= 2:
        timeline_items.append(f"- **Semana 1**: Kick-off, workshops iniciais e mapeamento de contexto")
    if weeks >= 3:
        timeline_items.append(f"- **Semana 2**: Entrevistas, análise de dados e documentação")
    if weeks >= 4:
        timeline_items.append(f"- **Semana 3**: Análise técnica, definição de requisitos e validações")
    if weeks >= 5:
        timeline_items.append(f"- **Semanas 4-{weeks}**: Consolidação, documentação final e apresentação")
    else:
        timeline_items.append(f"- **Semanas 2-{weeks}**: Consolidação, documentação final e apresentação")
    
    return f"""## 5. Cronograma Estimado

O cronograma estimado para a Fase 0 – Discovery é de **{weeks} semana(s)**, distribuídas da seguinte forma:

{chr(10).join(timeline_items)}

*Cronograma pode variar conforme complexidade e disponibilidade dos stakeholders.*
"""

