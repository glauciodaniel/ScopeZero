"""
Ferramentas de validação para agents.
"""
from typing import List, Dict, Any
from app.models import DiscoveryRequest


def validate_parameter_consistency(request: DiscoveryRequest) -> Dict[str, Any]:
    """
    Valida consistência entre parâmetros do request.
    
    Args:
        request: DiscoveryRequest a ser validado
        
    Returns:
        Dict com validações e inconsistências encontradas
    """
    issues = []
    suggestions = []
    
    # Validação: Regulação alta mas maturidade baixa
    if request.regulation_level >= 4 and request.ai_maturity <= 2:
        issues.append({
            "type": "inconsistency",
            "message": "Alto nível de regulação com baixa maturidade em IA pode indicar necessidade de Discovery mais extensa",
            "severity": "medium"
        })
        suggestions.append("Considerar aumentar amplitude do escopo para cobrir requisitos de compliance")
    
    # Validação: Urgência alta mas escopo amplo
    if request.urgency >= 4 and request.scope_breadth >= 4:
        issues.append({
            "type": "tension",
            "message": "Alta urgência combinada com escopo amplo pode ser desafiador",
            "severity": "low"
        })
        suggestions.append("Considerar priorizar entregas ou ajustar expectativas de prazo")
    
    # Validação: Importância estratégica alta mas maturidade baixa
    if request.strategic_importance >= 4 and request.ai_maturity <= 2:
        issues.append({
            "type": "opportunity",
            "message": "Projeto estratégico com baixa maturidade - Discovery é crucial para sucesso",
            "severity": "low"
        })
        suggestions.append("Recomendar Discovery mais detalhada para mitigar riscos")
    
    # Validação: Empresa pequena com regulação alta
    if request.company_size == "pequena" and request.regulation_level >= 4:
        issues.append({
            "type": "context",
            "message": "Empresa pequena com alta regulação pode ter necessidades específicas",
            "severity": "low"
        })
        suggestions.append("Considerar adaptar metodologia para contexto de startup/pequena empresa")
    
    return {
        "is_valid": len([i for i in issues if i["severity"] == "high"]) == 0,
        "issues": issues,
        "suggestions": suggestions
    }


def analyze_segment_context(segment: str) -> Dict[str, str]:
    """
    Analisa contexto do segmento/indústria.
    
    Args:
        segment: Segmento do cliente
        
    Returns:
        Dict com insights sobre o segmento
    """
    segment_insights = {
        "varejo": {
            "common_needs": "Otimização de estoque, personalização de experiência, análise de comportamento do consumidor",
            "regulatory_notes": "LGPD e proteção de dados do consumidor são críticos",
            "typical_ai_use_cases": "Recomendação, previsão de demanda, análise de sentimento"
        },
        "saúde": {
            "common_needs": "Análise de dados clínicos, diagnóstico assistido, otimização de recursos",
            "regulatory_notes": "ANVISA e LGPD com requisitos rigorosos de privacidade",
            "typical_ai_use_cases": "Análise de imagens médicas, predição de riscos, gestão de leitos"
        },
        "financeiro": {
            "common_needs": "Detecção de fraudes, análise de crédito, gestão de riscos",
            "regulatory_notes": "BACEN e regulamentações financeiras são críticas",
            "typical_ai_use_cases": "Scoring de crédito, detecção de anomalias, análise de mercado"
        },
        "manufacturing": {
            "common_needs": "Manutenção preditiva, otimização de produção, controle de qualidade",
            "regulatory_notes": "Normas ISO e segurança industrial",
            "typical_ai_use_cases": "Visão computacional, IoT analytics, otimização de processos"
        }
    }
    
    segment_lower = segment.lower()
    for key, value in segment_insights.items():
        if key in segment_lower:
            return value
    
    return {
        "common_needs": "Análise específica do segmento recomendada",
        "regulatory_notes": "Verificar requisitos regulatórios específicos do segmento",
        "typical_ai_use_cases": "Casos de uso variam conforme segmento"
    }

