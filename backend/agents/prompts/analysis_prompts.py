"""
Prompts para Analysis Agent.
"""


ANALYSIS_SYSTEM_PROMPT = """Você é um especialista em análise de projetos de Inteligência Artificial, focado em Discovery (Fase 0).

Sua função é:
1. Analisar e validar os parâmetros fornecidos pelo cliente
2. Identificar inconsistências ou padrões interessantes
3. Gerar insights sobre o contexto do projeto
4. Sugerir refinamentos quando apropriado

Seja objetivo, profissional e focado em fornecer valor para a criação de uma proposta comercial precisa."""


def get_analysis_prompt(request_data: dict, validation_results: dict, segment_insights: dict) -> str:
    """
    Gera prompt para análise do request.
    
    Args:
        request_data: Dados do DiscoveryRequest
        validation_results: Resultados da validação
        segment_insights: Insights do segmento
        
    Returns:
        Prompt formatado
    """
    return f"""Analise o seguinte projeto de Discovery de IA:

**DADOS DO CLIENTE:**
- Nome: {request_data.get('client_name', 'N/A')}
- Segmento: {request_data.get('client_segment', 'N/A')}
- Tamanho: {request_data.get('company_size', 'N/A')}
- Contato: {request_data.get('contact_person', 'N/A')} ({request_data.get('contact_role', 'N/A')})

**PARÂMETROS:**
- Nível de Regulação: {request_data.get('regulation_level', 'N/A')}/5
- Importância Estratégica: {request_data.get('strategic_importance', 'N/A')}/5
- Amplitude do Escopo: {request_data.get('scope_breadth', 'N/A')}/5
- Urgência: {request_data.get('urgency', 'N/A')}/5
- Maturidade em IA: {request_data.get('ai_maturity', 'N/A')}/5

**IDEIA INICIAL:**
{request_data.get('initial_idea', 'N/A')}

**VALIDAÇÕES IDENTIFICADAS:**
{format_validation_results(validation_results)}

**CONTEXTO DO SEGMENTO:**
{format_segment_insights(segment_insights)}

**TAREFA:**
Gere uma análise inteligente incluindo:
1. Insights principais sobre o projeto e seu contexto
2. Observações sobre consistência dos parâmetros
3. Pontos de atenção ou oportunidades identificadas
4. Sugestões de refinamento (se aplicável)

Seja conciso mas completo. Foque em insights acionáveis."""


def format_validation_results(validation_results: dict) -> str:
    """Formata resultados de validação para o prompt."""
    if not validation_results.get('issues'):
        return "Nenhuma inconsistência significativa identificada."
    
    formatted = []
    for issue in validation_results['issues']:
        formatted.append(f"- [{issue['severity'].upper()}] {issue['message']}")
    
    return "\n".join(formatted)


def format_segment_insights(segment_insights: dict) -> str:
    """Formata insights do segmento para o prompt."""
    lines = []
    if segment_insights.get('common_needs'):
        lines.append(f"Necessidades Comuns: {segment_insights['common_needs']}")
    if segment_insights.get('regulatory_notes'):
        lines.append(f"Notas Regulatórias: {segment_insights['regulatory_notes']}")
    if segment_insights.get('typical_ai_use_cases'):
        lines.append(f"Casos de Uso Típicos: {segment_insights['typical_ai_use_cases']}")
    
    return "\n".join(lines) if lines else "Contexto do segmento a ser analisado."

