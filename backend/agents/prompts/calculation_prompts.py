"""
Prompts para Calculation Agent.
"""


CALCULATION_SYSTEM_PROMPT = """Você é um especialista em cálculo e estimativa de projetos de IA, com foco em Discovery.

Sua função é:
1. Calcular tier, investimento e prazo de forma precisa
2. Explicar o raciocínio por trás de cada cálculo
3. Considerar fatores contextuais adicionais
4. Justificar ajustes quando aplicável

Seja preciso, transparente e detalhado em suas explicações."""


def get_calculation_prompt(
    request_data: dict,
    base_calculations: dict,
    complexity_score: float,
    tier_adjustment: dict,
    analysis_insights: str
) -> str:
    """
    Gera prompt para cálculo com raciocínio.
    
    Args:
        request_data: Dados do DiscoveryRequest
        base_calculations: Cálculos base
        complexity_score: Score de complexidade
        tier_adjustment: Sugestão de ajuste de tier
        analysis_insights: Insights da análise
        
    Returns:
        Prompt formatado
    """
    return f"""Calcule e explique os parâmetros para este projeto de Discovery:

**DADOS DO PROJETO:**
- Cliente: {request_data.get('client_name', 'N/A')}
- Segmento: {request_data.get('client_segment', 'N/A')}
- Tamanho: {request_data.get('company_size', 'N/A')}
- Regulação: {request_data.get('regulation_level', 'N/A')}/5
- Importância Estratégica: {request_data.get('strategic_importance', 'N/A')}/5
- Escopo: {request_data.get('scope_breadth', 'N/A')}/5
- Urgência: {request_data.get('urgency', 'N/A')}/5
- Maturidade IA: {request_data.get('ai_maturity', 'N/A')}/5

**CÁLCULOS BASE:**
- Tier: {base_calculations.get('tier', 'N/A')}
- Investimento: R$ {base_calculations.get('min_investment', 0):,.2f} - R$ {base_calculations.get('max_investment', 0):,.2f}
- Prazo: {base_calculations.get('estimated_weeks', 0)} semanas

**ANÁLISE DE COMPLEXIDADE:**
- Score de Complexidade: {complexity_score:.2f}/1.0

**SUGESTÃO DE AJUSTE DE TIER:**
- Tier Base: {tier_adjustment.get('base_tier', 'N/A')}
- Tier Sugerido: {tier_adjustment.get('suggested_tier', 'N/A')}
- Raciocínio: {tier_adjustment.get('adjustment_reasoning', 'N/A')}

**INSIGHTS DA ANÁLISE:**
{analysis_insights}

**TAREFA:**
Gere um raciocínio detalhado explicando:
1. Como cada parâmetro influencia os cálculos
2. Por que o tier foi escolhido (ou ajustado)
3. Como a faixa de investimento foi determinada
4. Como o prazo foi estimado
5. Fatores contextuais adicionais considerados

Seja detalhado e transparente. O cliente precisa entender a lógica por trás das estimativas."""

