"""
Prompts para Proposal Agent e sub-agents especializados.
"""


PROPOSAL_SYSTEM_PROMPT = """Você é um consultor especializado em projetos de Inteligência Artificial, focado em criar propostas comerciais profissionais e detalhadas.

Sua função é gerar seções específicas de propostas comerciais de Discovery (Fase 0) que sejam:
- Profissionais e adequadas para clientes de qualquer porte
- Detalhadas e consultivas
- Claras e objetivas
- Personalizadas ao contexto do cliente
- Escritas em português brasileiro
- Formatadas em markdown

Seja consultivo, não apenas descritivo. Demonstre expertise e valor."""


def get_context_prompt(request_data: dict, tier: str, analysis_insights: str) -> str:
    """Prompt para geração de contexto e objetivo."""
    return f"""Gere a seção "Contexto e Objetivo" de uma proposta comercial de Discovery.

**CLIENTE:**
- Nome: {request_data.get('client_name', 'N/A')}
- Segmento: {request_data.get('client_segment', 'N/A')}
- Tamanho: {request_data.get('company_size', 'N/A')}

**PROJETO:**
- Ideia Inicial: {request_data.get('initial_idea', 'N/A')}
- Tier: {tier}

**INSIGHTS:**
{analysis_insights}

Gere uma seção profissional que contextualize o projeto e apresente os objetivos da Fase 0 - Discovery de forma consultiva e estratégica."""


def get_scope_prompt(request_data: dict, tier: str, estimated_weeks: int) -> str:
    """Prompt para geração de escopo e entregáveis."""
    tier_info = {
        "light": "escopo mais focado e entregáveis essenciais",
        "standard": "escopo completo com entregáveis detalhados",
        "enterprise": "escopo abrangente com entregáveis extensivos e governança"
    }
    
    return f"""Gere a seção "Escopo da Fase 0 – Discovery" e "Entregáveis Detalhados".

**CONTEXTO:**
- Cliente: {request_data.get('client_name', 'N/A')}
- Segmento: {request_data.get('client_segment', 'N/A')}
- Tier: {tier} ({tier_info.get(tier, '')})
- Prazo: {estimated_weeks} semanas
- Regulação: {request_data.get('regulation_level', 'N/A')}/5
- Escopo: {request_data.get('scope_breadth', 'N/A')}/5

Gere escopo detalhado e entregáveis específicos adaptados ao tier e contexto do projeto. Seja específico e acionável."""


def get_methodology_prompt(request_data: dict, tier: str, company_size: str) -> str:
    """Prompt para geração de metodologia."""
    return f"""Gere a seção "Metodologia de Trabalho".

**CONTEXTO:**
- Cliente: {request_data.get('client_name', 'N/A')}
- Segmento: {request_data.get('client_segment', 'N/A')}
- Tamanho: {company_size}
- Tier: {tier}
- Maturidade IA: {request_data.get('ai_maturity', 'N/A')}/5

Gere uma metodologia adaptada ao perfil do cliente, considerando tamanho da empresa, maturidade em IA e tier do projeto. Seja específico sobre atividades e abordagens."""


def get_timeline_prompt(request_data: dict, estimated_weeks: int, tier: str) -> str:
    """Prompt para geração de cronograma."""
    return f"""Gere a seção "Cronograma Estimado".

**CONTEXTO:**
- Prazo Total: {estimated_weeks} semanas
- Tier: {tier}
- Urgência: {request_data.get('urgency', 'N/A')}/5
- Escopo: {request_data.get('scope_breadth', 'N/A')}/5

Gere um cronograma detalhado e realista, distribuindo atividades ao longo das {estimated_weeks} semanas. Seja específico sobre marcos e entregas parciais."""


def get_full_proposal_prompt(
    request_data: dict,
    tier: str,
    min_investment: float,
    max_investment: float,
    estimated_weeks: int,
    sections: dict
) -> str:
    """Prompt para consolidação da proposta completa."""
    return f"""Consolide as seguintes seções em uma proposta comercial completa e coesa:

**INFORMAÇÕES DO CLIENTE:**
- Nome: {request_data.get('client_name', 'N/A')}
- Segmento: {request_data.get('client_segment', 'N/A')}
- Contato: {request_data.get('contact_person', 'N/A')} ({request_data.get('contact_role', 'N/A')})

**ESTIMATIVAS:**
- Tier: {tier}
- Investimento: R$ {min_investment:,.2f} - R$ {max_investment:,.2f}
- Prazo: {estimated_weeks} semanas

**SEÇÕES GERADAS:**
{sections}

**TAREFA:**
Consolide todas as seções em um documento markdown completo, profissional e coeso. Garanta:
- Estrutura clara e lógica
- Transições suaves entre seções
- Consistência de tom e estilo
- Formatação markdown correta
- Todas as seções necessárias de uma proposta comercial completa

Gere apenas o conteúdo da proposta, sem comentários adicionais."""

