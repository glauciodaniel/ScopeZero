"""
Analysis Agent - Validação e análise inteligente de projetos Discovery.
"""
import os
import sys
from pathlib import Path
from typing import Dict, Tuple

# Adiciona o diretório raiz ao path
root_dir = Path(__file__).parent.parent.parent
sys.path.insert(0, str(root_dir))
sys.path.insert(0, str(root_dir / "backend"))

try:
    from langchain_google_genai import ChatGoogleGenerativeAI
    from langchain.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False

from app.models import DiscoveryRequest
from agents.tools.validation_tools import validate_parameter_consistency, analyze_segment_context
from agents.prompts.analysis_prompts import ANALYSIS_SYSTEM_PROMPT, get_analysis_prompt


def analyze_request(request: DiscoveryRequest) -> Tuple[str, str]:
    """
    Analisa o request e gera insights e sugestões.
    
    Args:
        request: DiscoveryRequest a ser analisado
        
    Returns:
        Tuple (analysis_insights, validation_suggestions)
    """
    # Validação usando tools
    validation_results = validate_parameter_consistency(request)
    segment_insights = analyze_segment_context(request.client_segment)
    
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
    
    # Se LangChain não disponível, retornar análise básica
    if not LANGCHAIN_AVAILABLE:
        return _generate_basic_analysis(validation_results, segment_insights, request_data)
    
    # Gerar análise usando LLM
    api_key = os.getenv("GOOGLE_GEMINI_API_KEY")
    if not api_key:
        return _generate_basic_analysis(validation_results, segment_insights, request_data)
    
    try:
        llm = ChatGoogleGenerativeAI(
            model="gemini-pro",
            google_api_key=api_key,
            temperature=0.7
        )
        
        prompt = get_analysis_prompt(request_data, validation_results, segment_insights)
        
        messages = [
            SystemMessagePromptTemplate.from_template(ANALYSIS_SYSTEM_PROMPT).format(),
            HumanMessagePromptTemplate.from_template(prompt).format()
        ]
        
        response = llm.invoke(messages)
        analysis_text = response.content if hasattr(response, 'content') else str(response)
        
        # Extrair insights e sugestões
        insights = analysis_text
        suggestions = _extract_suggestions(validation_results)
        
        return insights, suggestions
        
    except Exception as e:
        print(f"Erro ao gerar análise com LLM: {e}")
        return _generate_basic_analysis(validation_results, segment_insights, request_data)


def _generate_basic_analysis(
    validation_results: Dict,
    segment_insights: Dict,
    request_data: Dict
) -> Tuple[str, str]:
    """Gera análise básica sem LLM."""
    insights_parts = []
    
    # Insights do segmento
    if segment_insights.get('common_needs'):
        insights_parts.append(f"**Contexto do Segmento:** {segment_insights['common_needs']}")
    
    # Insights de validação
    if validation_results.get('issues'):
        insights_parts.append("\n**Observações:**")
        for issue in validation_results['issues']:
            insights_parts.append(f"- {issue['message']}")
    
    insights = "\n".join(insights_parts) if insights_parts else "Análise básica do projeto realizada."
    
    suggestions = _extract_suggestions(validation_results)
    
    return insights, suggestions


def _extract_suggestions(validation_results: Dict) -> str:
    """Extrai sugestões dos resultados de validação."""
    if not validation_results.get('suggestions'):
        return ""
    
    return "\n".join(f"- {s}" for s in validation_results['suggestions'])

