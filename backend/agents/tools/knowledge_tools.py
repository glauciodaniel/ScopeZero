"""
Ferramentas de conhecimento para agents.
"""
from typing import Dict, List


def get_discovery_best_practices() -> Dict[str, List[str]]:
    """
    Retorna melhores práticas para Discovery.
    
    Returns:
        Dict com práticas por categoria
    """
    return {
        "methodology": [
            "Workshops colaborativos com stakeholders-chave",
            "Entrevistas estruturadas com diferentes perfis",
            "Análise de documentação existente",
            "Avaliação de dados disponíveis",
            "Benchmarking de soluções similares"
        ],
        "deliverables": [
            "Documento de análise de contexto organizacional",
            "Especificação de requisitos funcionais e não-funcionais",
            "Análise de viabilidade técnica",
            "Roadmap e recomendações estratégicas",
            "Apresentação executiva"
        ],
        "risks": [
            "Falta de clareza nos objetivos de negócio",
            "Dados insuficientes ou de baixa qualidade",
            "Resistência organizacional à mudança",
            "Requisitos regulatórios não mapeados",
            "Expectativas desalinhadas sobre IA"
        ],
        "success_factors": [
            "Envolvimento ativo de stakeholders",
            "Acesso a dados e documentação",
            "Ambiente colaborativo e transparente",
            "Definição clara de objetivos",
            "Alinhamento entre negócio e tecnologia"
        ]
    }


def get_tier_characteristics() -> Dict[str, Dict[str, str]]:
    """
    Retorna características de cada tier.
    
    Returns:
        Dict com características por tier
    """
    return {
        "light": {
            "description": "Projeto de menor complexidade, adequado para empresas menores com requisitos básicos",
            "typical_duration": "2-4 semanas",
            "focus": "Validação rápida de viabilidade e definição de escopo básico",
            "stakeholders": "Time pequeno e ágil"
        },
        "standard": {
            "description": "Projeto de complexidade média, adequado para empresas estabelecidas com necessidades moderadas",
            "typical_duration": "4-6 semanas",
            "focus": "Análise detalhada de contexto, requisitos e viabilidade técnica",
            "stakeholders": "Múltiplos departamentos envolvidos"
        },
        "enterprise": {
            "description": "Projeto de alta complexidade, adequado para grandes corporações ou empresas reguladas",
            "typical_duration": "6-8 semanas",
            "focus": "Análise abrangente com foco em governança, compliance e arquitetura",
            "stakeholders": "Múltiplos níveis hierárquicos e áreas de negócio"
        }
    }

