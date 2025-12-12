"""
Gerador de texto de proposta comercial usando LLM (Google Gemini).
"""
import os
import sys
from pathlib import Path
from typing import Optional

# Adiciona o diretório raiz ao path
root_dir = Path(__file__).parent.parent.parent
sys.path.insert(0, str(root_dir))
sys.path.insert(0, str(root_dir / "backend"))

try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

from app.models import DiscoveryRequest, Tier


def generate_proposal_text(
    request: DiscoveryRequest,
    tier: Tier,
    min_investment: float,
    max_investment: float,
    estimated_weeks: int
) -> str:
    """
    Gera o texto completo da proposta comercial usando Google Gemini.
    
    Args:
        request: DiscoveryRequest com informações do cliente
        tier: Tier calculado
        min_investment: Investimento mínimo
        max_investment: Investimento máximo
        estimated_weeks: Semanas estimadas
        
    Returns:
        Texto completo da proposta em markdown
    """
    api_key = os.getenv("GOOGLE_GEMINI_API_KEY")
    
    if not api_key or not GEMINI_AVAILABLE:
        # Se não houver API key ou biblioteca não disponível, retorna template estático
        return _generate_static_proposal(
            request, tier, min_investment, max_investment, estimated_weeks
        )
    
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-pro')
        
        tier_names = {
            "light": "Light",
            "standard": "Standard",
            "enterprise": "Enterprise"
        }
        
        prompt = f"""Você é um consultor especializado em projetos de Inteligência Artificial. 
Gere uma proposta comercial profissional e detalhada para a Fase 0 – Discovery de um projeto de IA.

**INFORMAÇÕES DO CLIENTE:**
- Nome: {request.client_name}
- Segmento: {request.client_segment}
- Tamanho: {request.company_size}
- Contato: {request.contact_person} ({request.contact_role})
- Ideia Inicial: {request.initial_idea}

**PARÂMETROS DO PROJETO:**
- Tier: {tier_names[tier]}
- Nível de Regulação: {request.regulation_level}/5
- Importância Estratégica: {request.strategic_importance}/5
- Amplitude do Escopo: {request.scope_breadth}/5
- Urgência: {request.urgency}/5
- Maturidade em IA: {request.ai_maturity}/5

**ESTIMATIVAS:**
- Faixa de Investimento: R$ {min_investment:,.2f} - R$ {max_investment:,.2f}
- Prazo Estimado: {estimated_weeks} semana(s)

**ESTRUTURA DA PROPOSTA (em markdown):**

1. **Título** - Título profissional e impactante
2. **Contexto e Objetivo** - Contextualize o projeto e objetivos da Fase 0
3. **Escopo da Fase 0 – Discovery** - Detalhe o que será feito nesta fase
4. **Entregáveis Detalhados** - Liste todos os entregáveis específicos
5. **Metodologia de Trabalho** - Descreva como será conduzido o trabalho
6. **Cronograma Estimado** - Detalhe o cronograma de {estimated_weeks} semanas
7. **Faixa de Investimento** - Apresente a faixa de investimento de forma profissional
8. **Premissas e Limitações** - Liste premissas e limitações importantes
9. **Próximos Passos** - Indique os próximos passos após a Discovery

A proposta deve ser:
- Profissional e adequada para clientes de qualquer porte
- Detalhada e consultiva
- Clara e objetiva
- Escrita em português brasileiro
- Formatada em markdown

Gere apenas o conteúdo da proposta, sem comentários adicionais."""

        response = model.generate_content(
            prompt,
            generation_config=genai.types.GenerationConfig(
                temperature=0.7,
                max_output_tokens=2000,
            )
        )
        
        proposal_text = response.text.strip()
        return proposal_text
        
    except Exception as e:
        # Em caso de erro, retorna template estático
        print(f"Erro ao gerar proposta com Gemini: {e}")
        return _generate_static_proposal(
            request, tier, min_investment, max_investment, estimated_weeks
        )


def _generate_static_proposal(
    request: DiscoveryRequest,
    tier: Tier,
    min_investment: float,
    max_investment: float,
    estimated_weeks: int
) -> str:
    """
    Gera uma proposta estática quando LLM não está disponível.
    
    Args:
        request: DiscoveryRequest
        tier: Tier calculado
        min_investment: Investimento mínimo
        max_investment: Investimento máximo
        estimated_weeks: Semanas estimadas
        
    Returns:
        Texto da proposta em markdown
    """
    tier_names = {
        "light": "Light",
        "standard": "Standard",
        "enterprise": "Enterprise"
    }
    
    proposal = f"""# Proposta Comercial - Fase 0: Discovery

## Projeto de Inteligência Artificial para {request.client_name}

---

## 1. Contexto e Objetivo

A presente proposta tem como objetivo apresentar o escopo, metodologia e investimento para a execução da **Fase 0 – Discovery** de um projeto de Inteligência Artificial para {request.client_name}, empresa do segmento de {request.client_segment}.

A Fase 0 – Discovery é fundamental para garantir o sucesso do projeto, permitindo uma compreensão profunda do contexto organizacional, necessidades de negócio, viabilidade técnica e definição clara dos requisitos antes da implementação.

**Objetivo Principal:**
{request.initial_idea}

---

## 2. Escopo da Fase 0 – Discovery

A Fase 0 – Discovery compreende um conjunto estruturado de atividades de análise, pesquisa e definição, com foco em:

- **Análise de Contexto Organizacional**: Compreensão da estrutura, processos e cultura organizacional
- **Mapeamento de Necessidades de Negócio**: Identificação e priorização de oportunidades de valor
- **Avaliação de Viabilidade Técnica**: Análise de infraestrutura, dados disponíveis e requisitos técnicos
- **Definição de Requisitos**: Especificação detalhada de funcionalidades, integrações e entregas esperadas
- **Análise de Riscos e Oportunidades**: Identificação de riscos técnicos, organizacionais e de negócio
- **Recomendações Estratégicas**: Proposta de arquitetura, tecnologias e abordagem recomendada

---

## 3. Entregáveis Detalhados

Ao final da Fase 0 – Discovery, serão entregues:

1. **Documento de Análise de Contexto**
   - Mapeamento organizacional e de stakeholders
   - Análise de processos e fluxos atuais
   - Identificação de gaps e oportunidades

2. **Documento de Requisitos Funcionais e Não-Funcionais**
   - Especificação detalhada de funcionalidades
   - Requisitos de performance, segurança e escalabilidade
   - Critérios de aceite

3. **Análise de Viabilidade Técnica**
   - Avaliação de infraestrutura e dados disponíveis
   - Análise de tecnologias e ferramentas recomendadas
   - Identificação de dependências e integrações

4. **Roadmap e Recomendações**
   - Proposta de arquitetura e abordagem técnica
   - Roadmap de implementação sugerido
   - Estimativas de esforço e investimento para próximas fases

5. **Apresentação Executiva**
   - Resumo executivo dos principais achados
   - Recomendações estratégicas
   - Próximos passos

---

## 4. Metodologia de Trabalho

A Fase 0 – Discovery será conduzida através de uma metodologia estruturada, incluindo:

- **Workshops de Descoberta**: Sessões colaborativas com stakeholders-chave
- **Entrevistas Estruturadas**: Conversas individuais com diferentes perfis da organização
- **Análise de Documentação**: Revisão de documentos, processos e sistemas existentes
- **Análise de Dados**: Avaliação de qualidade, disponibilidade e adequação dos dados
- **Pesquisa e Benchmarking**: Análise de soluções similares e melhores práticas do mercado
- **Revisões e Validações**: Sessões de validação com stakeholders para garantir alinhamento

---

## 5. Cronograma Estimado

O cronograma estimado para a Fase 0 – Discovery é de **{estimated_weeks} semana(s)**, distribuídas da seguinte forma:

- **Semana 1**: Kick-off, workshops iniciais e mapeamento de contexto
- **Semana 2**: Entrevistas, análise de dados e documentação
- **Semana 3**: Análise técnica, definição de requisitos e validações
- **Semana 4+**: Consolidação, documentação final e apresentação

*Cronograma pode variar conforme complexidade e disponibilidade dos stakeholders.*

---

## 6. Faixa de Investimento

O investimento estimado para a Fase 0 – Discovery está na faixa de:

**R$ {min_investment:,.2f} - R$ {max_investment:,.2f}**

Esta faixa considera:
- Complexidade do projeto (Tier: {tier_names[tier]})
- Tamanho e estrutura organizacional
- Nível de regulação e compliance
- Escopo e amplitude do projeto
- Urgência e prazos

*Valores podem ser ajustados conforme escopo final definido em conjunto.*

---

## 7. Premissas e Limitações

**Premissas:**
- Disponibilidade de stakeholders-chave para participação em workshops e entrevistas
- Acesso a documentação, sistemas e dados necessários para análise
- Ambiente colaborativo e de transparência para discussão de desafios e oportunidades

**Limitações:**
- A Fase 0 – Discovery não inclui desenvolvimento ou implementação de soluções
- Estimativas de esforço e investimento para fases seguintes são preliminares
- Escopo pode ser refinado durante a execução da Discovery

---

## 8. Próximos Passos

Após a conclusão da Fase 0 – Discovery, os próximos passos serão:

1. **Revisão e Aprovação**: Revisão dos entregáveis e aprovação para próxima fase
2. **Definição de Escopo**: Refinamento do escopo para PoC ou Projeto Completo
3. **Planejamento Detalhado**: Elaboração de plano de trabalho detalhado para próxima fase
4. **Kick-off da Próxima Fase**: Início da execução conforme roadmap definido

---

**Contato para Dúvidas:**
{request.contact_person} - {request.contact_role}

---

*Esta proposta é válida por 30 dias a partir da data de emissão.*
"""
    
    return proposal

