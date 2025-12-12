"""
Lógica de cálculo para propostas de Discovery.
"""
import sys
from pathlib import Path

# Adiciona o diretório raiz ao path para importar módulos existentes
root_dir = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(root_dir / "src"))

from src.classification import classify_project
from src.org_maturity import calculate_maturity_multiplier
from src.estimation import estimate_project_price
from app.models import DiscoveryRequest, Tier, CompanySize
from app.logic.parameter_mapper import map_to_project_input, map_to_maturity_input


def calculate_discovery_tier(request: DiscoveryRequest) -> Tier:
    """
    Calcula o tier do projeto Discovery baseado em uma combinação de parâmetros.
    
    Light: pequena/média empresa, baixa regulação, importância/escopo baixos
    Standard: média/grande empresa, regulação média, importância/escopo médios
    Enterprise: grande/enterprise regulada, alta regulação, importância/escopo altos
    
    Args:
        request: DiscoveryRequest com todos os parâmetros
        
    Returns:
        Tier calculado (light, standard ou enterprise)
    """
    # Score baseado em múltiplos fatores
    size_score = {
        "pequena": 1,
        "media": 2,
        "grande": 3,
        "enterprise_regulada": 5
    }
    
    # Calcular score combinado
    combined_score = (
        size_score.get(request.company_size, 2) * 0.3 +
        request.regulation_level * 0.3 +
        request.strategic_importance * 0.2 +
        request.scope_breadth * 0.2
    )
    
    # Determinar tier baseado no score
    if combined_score <= 2.5:
        return "light"
    elif combined_score <= 4.0:
        return "standard"
    else:
        return "enterprise"


def calculate_investment_range(request: DiscoveryRequest) -> tuple[float, float]:
    """
    Calcula a faixa de investimento usando a lógica existente adaptada para Discovery.
    
    Args:
        request: DiscoveryRequest com todos os parâmetros
        
    Returns:
        Tupla (min_investment, max_investment) em R$
    """
    # Mapear para modelos existentes
    project_input = map_to_project_input(request)
    maturity_input = map_to_maturity_input(request)
    
    # Classificar projeto (sempre será "discovery" neste contexto)
    category, _ = classify_project(project_input)
    
    # Calcular multiplicador de maturidade
    multiplier, _ = calculate_maturity_multiplier(maturity_input)
    
    # Calcular faixa de preço
    price_range = estimate_project_price(category, multiplier)
    
    return price_range.min_price, price_range.max_price


def calculate_estimated_weeks(request: DiscoveryRequest) -> int:
    """
    Calcula semanas estimadas baseado em scope_breadth + urgency + company_size.
    
    Fórmula: base_weeks = (scope_breadth + urgency) / 2
    Ajuste por tamanho: pequena (x0.8), média (x1.0), grande (x1.2), enterprise (x1.5)
    Range: 2-8 semanas típico
    
    Args:
        request: DiscoveryRequest com todos os parâmetros
        
    Returns:
        Número de semanas estimadas
    """
    # Base: média de scope_breadth e urgency
    base_weeks = (request.scope_breadth + request.urgency) / 2
    
    # Ajuste por tamanho da empresa
    size_multiplier = {
        "pequena": 0.8,
        "media": 1.0,
        "grande": 1.2,
        "enterprise_regulada": 1.5
    }
    
    multiplier = size_multiplier.get(request.company_size, 1.0)
    estimated_weeks = base_weeks * multiplier
    
    # Garantir range mínimo e máximo
    estimated_weeks = max(2, min(8, int(round(estimated_weeks))))
    
    return estimated_weeks


def generate_justification(
    request: DiscoveryRequest,
    tier: Tier,
    min_investment: float,
    max_investment: float,
    estimated_weeks: int
) -> str:
    """
    Gera texto justificativo do cálculo.
    
    Args:
        request: DiscoveryRequest original
        tier: Tier calculado
        min_investment: Investimento mínimo
        max_investment: Investimento máximo
        estimated_weeks: Semanas estimadas
        
    Returns:
        Texto justificativo
    """
    tier_names = {
        "light": "Light",
        "standard": "Standard",
        "enterprise": "Enterprise"
    }
    
    tier_description = {
        "light": "projeto de menor complexidade, adequado para empresas menores com requisitos básicos",
        "standard": "projeto de complexidade média, adequado para empresas estabelecidas com necessidades moderadas",
        "enterprise": "projeto de alta complexidade, adequado para grandes corporações ou empresas reguladas com requisitos rigorosos"
    }
    
    size_description = {
        "pequena": "empresa pequena",
        "media": "empresa de médio porte",
        "grande": "empresa grande",
        "enterprise_regulada": "empresa enterprise regulada"
    }
    
    justification = f"""O projeto foi classificado como **{tier_names[tier]}** ({tier_description[tier]}).

**Fatores considerados:**
- Tamanho da empresa: {size_description.get(request.company_size, request.company_size)}
- Nível de regulação: {request.regulation_level}/5
- Importância estratégica: {request.strategic_importance}/5
- Amplitude do escopo: {request.scope_breadth}/5
- Urgência: {request.urgency}/5
- Maturidade em IA: {request.ai_maturity}/5

**Estimativas:**
- Faixa de investimento: R$ {min_investment:,.2f} - R$ {max_investment:,.2f}
- Prazo estimado: {estimated_weeks} semana(s)

Esta estimativa considera a complexidade organizacional, requisitos de governança e compliance, além da infraestrutura de dados disponível."""
    
    return justification

