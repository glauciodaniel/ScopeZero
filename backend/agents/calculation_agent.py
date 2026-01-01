"""
Calculation Agent - Cálculos inteligentes com raciocínio explicável.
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
    from langchain.prompts import SystemMessagePromptTemplate, HumanMessagePromptTemplate
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False

from app.models import DiscoveryRequest, Tier
from agents.tools.calculation_tools import (
    get_base_calculations,
    calculate_complexity_score,
    suggest_tier_adjustment
)
from agents.prompts.calculation_prompts import CALCULATION_SYSTEM_PROMPT, get_calculation_prompt


def calculate_with_reasoning(
    request: DiscoveryRequest,
    analysis_insights: str
) -> Tuple[Dict[str, any], str]:
    """
    Calcula parâmetros com raciocínio detalhado.
    
    Args:
        request: DiscoveryRequest
        analysis_insights: Insights da análise
        
    Returns:
        Tuple (calculations_dict, reasoning_text)
    """
    # Obter cálculos base
    base_calculations = get_base_calculations(request)
    
    # Calcular complexidade adicional
    complexity_score = calculate_complexity_score(request)
    
    # Sugerir ajuste de tier
    tier_adjustment = suggest_tier_adjustment(
        base_calculations["tier"],
        complexity_score,
        request
    )
    
    # Aplicar ajuste de tier se sugerido
    final_tier = tier_adjustment["suggested_tier"]
    if final_tier != base_calculations["tier"]:
        base_calculations["tier"] = final_tier
        # Ajustar investimento baseado no novo tier (simplificado)
        # Em produção, poderia recalcular investimento
    
    # Preparar dados do request
    request_data = {
        "client_name": request.client_name,
        "client_segment": request.client_segment,
        "company_size": request.company_size,
        "regulation_level": request.regulation_level,
        "strategic_importance": request.strategic_importance,
        "scope_breadth": request.scope_breadth,
        "urgency": request.urgency,
        "ai_maturity": request.ai_maturity
    }
    
    # Gerar raciocínio
    if not LANGCHAIN_AVAILABLE:
        reasoning = _generate_basic_reasoning(
            base_calculations,
            complexity_score,
            tier_adjustment,
            request_data
        )
        return base_calculations, reasoning
    
    api_key = os.getenv("GOOGLE_GEMINI_API_KEY")
    if not api_key:
        reasoning = _generate_basic_reasoning(
            base_calculations,
            complexity_score,
            tier_adjustment,
            request_data
        )
        return base_calculations, reasoning
    
    try:
        llm = ChatGoogleGenerativeAI(
            model="gemini-pro",
            google_api_key=api_key,
            temperature=0.5  # Mais determinístico para cálculos
        )
        
        prompt = get_calculation_prompt(
            request_data,
            base_calculations,
            complexity_score,
            tier_adjustment,
            analysis_insights
        )
        
        messages = [
            SystemMessagePromptTemplate.from_template(CALCULATION_SYSTEM_PROMPT).format(),
            HumanMessagePromptTemplate.from_template(prompt).format()
        ]
        
        response = llm.invoke(messages)
        reasoning = response.content if hasattr(response, 'content') else str(response)
        
        return base_calculations, reasoning
        
    except Exception as e:
        print(f"Erro ao gerar raciocínio com LLM: {e}")
        reasoning = _generate_basic_reasoning(
            base_calculations,
            complexity_score,
            tier_adjustment,
            request_data
        )
        return base_calculations, reasoning


def _generate_basic_reasoning(
    calculations: Dict,
    complexity_score: float,
    tier_adjustment: Dict,
    request_data: Dict
) -> str:
    """Gera raciocínio básico sem LLM."""
    parts = []
    
    parts.append(f"**Tier Calculado:** {calculations['tier']}")
    if tier_adjustment['suggested_tier'] != tier_adjustment['base_tier']:
        parts.append(f"  - Ajustado de {tier_adjustment['base_tier']} para {tier_adjustment['suggested_tier']}")
        parts.append(f"  - Razão: {tier_adjustment['adjustment_reasoning']}")
    
    parts.append(f"\n**Investimento:** R$ {calculations['min_investment']:,.2f} - R$ {calculations['max_investment']:,.2f}")
    parts.append(f"  - Baseado na categoria Discovery e multiplicador de complexidade organizacional")
    
    parts.append(f"\n**Prazo:** {calculations['estimated_weeks']} semanas")
    parts.append(f"  - Considerando amplitude do escopo ({request_data.get('scope_breadth', 'N/A')}/5) e urgência ({request_data.get('urgency', 'N/A')}/5)")
    
    parts.append(f"\n**Complexidade:** {complexity_score:.2f}/1.0")
    parts.append("  - Considera regulação, tamanho da empresa, escopo e maturidade")
    
    return "\n".join(parts)

