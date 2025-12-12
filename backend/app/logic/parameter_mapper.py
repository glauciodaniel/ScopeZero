"""
Mapeia os novos parâmetros da API para os modelos existentes do sistema CLI.
"""
import sys
from pathlib import Path

# Adiciona o diretório raiz ao path para importar módulos existentes
root_dir = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(root_dir / "src"))
sys.path.insert(0, str(root_dir / "backend"))

from src.models import ProjectInput, MaturityInput
from app.models import DiscoveryRequest, CompanySize


def _normalize_to_three_scale(value: int) -> int:
    """
    Normaliza um valor de escala 1-5 para escala 1-3.
    
    Args:
        value: Valor entre 1 e 5
        
    Returns:
        Valor entre 1 e 3
    """
    if value <= 2:
        return 1
    elif value <= 4:
        return 2
    else:
        return 3


def map_to_project_input(request: DiscoveryRequest) -> ProjectInput:
    """
    Mapeia os parâmetros do DiscoveryRequest para ProjectInput.
    
    Mapeamento:
    - strategic_importance → impacto (normalizado de 1-5 para 1-3)
    - scope_breadth → escopo (normalizado de 1-5 para 1-3)
    - urgency → urgencia (normalizado de 1-5 para 1-3)
    - clareza: estimado baseado em ai_maturity (maior maturidade = maior clareza)
    
    Args:
        request: DiscoveryRequest com os parâmetros da requisição
        
    Returns:
        ProjectInput para uso na classificação do projeto
    """
    # Normalizar valores de 1-5 para 1-3
    impacto = _normalize_to_three_scale(request.strategic_importance)
    escopo = _normalize_to_three_scale(request.scope_breadth)
    urgencia = _normalize_to_three_scale(request.urgency)
    
    # Clareza estimada baseada na maturidade em IA
    # Se a maturidade é alta, assume-se maior clareza dos requisitos
    if request.ai_maturity >= 4:
        clareza = 3
    elif request.ai_maturity >= 3:
        clareza = 2
    else:
        clareza = 1
    
    return ProjectInput(
        impacto=impacto,
        clareza=clareza,
        escopo=escopo,
        urgencia=urgencia
    )


def map_to_maturity_input(request: DiscoveryRequest) -> MaturityInput:
    """
    Mapeia os parâmetros do DiscoveryRequest para MaturityInput.
    
    Mapeamento:
    - ai_maturity → maturidade_dados
    - regulation_level → compliance
    - auditoria: calculado baseado em regulation_level e company_size
    - complexidade_org: calculado baseado em company_size e regulation_level
    
    Args:
        request: DiscoveryRequest com os parâmetros da requisição
        
    Returns:
        MaturityInput para uso no cálculo do multiplicador de maturidade
    """
    # Mapeamento direto
    maturidade_dados = request.ai_maturity
    compliance = request.regulation_level
    
    # Auditoria: baseado em regulation_level (maior regulação = maior necessidade de auditoria)
    # Ajustado pelo tamanho da empresa (empresas maiores têm mais necessidade)
    auditoria_base = request.regulation_level
    
    size_multiplier = {
        "pequena": 0.8,
        "media": 1.0,
        "grande": 1.2,
        "enterprise_regulada": 1.5
    }
    
    auditoria_adjusted = int(auditoria_base * size_multiplier.get(request.company_size, 1.0))
    auditoria = max(1, min(5, auditoria_adjusted))  # Garantir range 1-5
    
    # Complexidade organizacional: baseado no tamanho da empresa e regulação
    complexity_map = {
        "pequena": 1,
        "media": 2,
        "grande": 4,
        "enterprise_regulada": 5
    }
    
    complexidade_base = complexity_map.get(request.company_size, 2)
    
    # Ajustar baseado em regulation_level (maior regulação aumenta complexidade)
    if request.regulation_level >= 4:
        complexidade_org = min(5, complexidade_base + 1)
    elif request.regulation_level <= 2:
        complexidade_org = max(1, complexidade_base - 1)
    else:
        complexidade_org = complexidade_base
    
    return MaturityInput(
        maturidade_dados=maturidade_dados,
        compliance=compliance,
        auditoria=auditoria,
        complexidade_org=complexidade_org
    )

