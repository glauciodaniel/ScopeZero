#!/usr/bin/env python3

import sys
from typing import Optional

from src.models import (
    ProjectInput,
    MaturityInput,
    EstimationResult
)
from src.classification import classify_project, get_category_description
from src.org_maturity import (
    calculate_maturity_multiplier,
    get_maturity_level_description,
    get_recommendation
)
from src.estimation import estimate_project_price, get_pricing_explanation


def print_welcome() -> None:
    """Display welcome message and tool description."""
    print("\n" + "=" * 70)
    print(" AGENTE DE PRECIFICAÇÃO DE PROJETOS DE IA - VERSÃO 0")
    print("=" * 70)
    print("\nBem-vindo ao sistema de estimativa de preços para projetos de IA.")
    print("Este agente irá:")
    print("  1. Classificar seu projeto (Discovery, PoC ou Projeto Completo)")
    print("  2. Avaliar a maturidade organizacional")
    print("  3. Gerar uma estimativa de preço personalizada")
    print("\n" + "-" * 70 + "\n")


def get_integer_input(
    prompt: str,
    min_value: int,
    max_value: int,
    description: Optional[str] = None
) -> int:
    """
    Get validated integer input from user.

    Args:
        prompt: The input prompt to display
        min_value: Minimum acceptable value
        max_value: Maximum acceptable value
        description: Optional description to display before prompt

    Returns:
        Validated integer within the specified range
    """
    if description:
        print(f"\n{description}")

    while True:
        try:
            user_input = input(f"{prompt} ({min_value}-{max_value}): ").strip()

            if not user_input:
                print(f"  ⚠ Erro: Entrada vazia. Por favor, digite um número entre {min_value} e {max_value}.")
                continue

            value = int(user_input)

            if value < min_value or value > max_value:
                print(f"  ⚠ Erro: Valor deve estar entre {min_value} e {max_value}.")
                continue

            return value

        except ValueError:
            print(f"  ⚠ Erro: Por favor, digite um número inteiro válido.")
        except KeyboardInterrupt:
            print("\n\nOperação cancelada pelo usuário.")
            sys.exit(0)


def collect_project_inputs() -> ProjectInput:
    """
    Collect project classification inputs from user.

    Returns:
        ProjectInput dataclass with validated inputs
    """
    print("\n" + "=" * 70)
    print(" ETAPA 1: CLASSIFICAÇÃO DO PROJETO")
    print("=" * 70)
    print("\nResponda as perguntas usando a escala de 1 a 3:")
    print("  1 = Baixo")
    print("  2 = Médio")
    print("  3 = Alto")

    impacto = get_integer_input(
        "Qual o IMPACTO esperado do projeto no negócio?",
        1, 3,
        "\n→ Impacto no Negócio: Considere retorno financeiro, vantagem competitiva, eficiência operacional"
    )

    clareza = get_integer_input(
        "Qual a CLAREZA dos requisitos e objetivos?",
        1, 3,
        "\n→ Clareza: Quão bem definidos estão os requisitos, objetivos e expectativas"
    )

    escopo = get_integer_input(
        "Qual o tamanho do ESCOPO e complexidade técnica?",
        1, 3,
        "\n→ Escopo: Tamanho do projeto, número de funcionalidades, integrações necessárias"
    )

    urgencia = get_integer_input(
        "Qual o nível de URGÊNCIA para entrega?",
        1, 3,
        "\n→ Urgência: Sensibilidade ao tempo, pressões de mercado, janelas de oportunidade"
    )

    return ProjectInput(
        impacto=impacto,
        clareza=clareza,
        escopo=escopo,
        urgencia=urgencia
    )


def collect_maturity_inputs() -> MaturityInput:
    """
    Collect organizational maturity inputs from user.

    Returns:
        MaturityInput dataclass with validated inputs
    """
    print("\n" + "=" * 70)
    print(" ETAPA 2: AVALIAÇÃO DE MATURIDADE ORGANIZACIONAL")
    print("=" * 70)
    print("\nResponda as perguntas usando a escala de 1 a 5:")
    print("  1 = Muito Baixo / Ad-hoc")
    print("  2 = Baixo / Inicial")
    print("  3 = Médio / Definido")
    print("  4 = Alto / Gerenciado")
    print("  5 = Muito Alto / Otimizado")

    maturidade_dados = get_integer_input(
        "Qual a MATURIDADE DA INFRAESTRUTURA DE DADOS?",
        1, 5,
        "\n→ Maturidade de Dados: Qualidade, governança, pipelines, disponibilidade de dados"
    )

    compliance = get_integer_input(
        "Qual o nível de COMPLIANCE e governança regulatória?",
        1, 5,
        "\n→ Compliance: Requisitos LGPD, SOC2, ISO, políticas de privacidade e segurança"
    )

    auditoria = get_integer_input(
        "Qual a capacidade de AUDITORIA e transparência?",
        1, 5,
        "\n→ Auditoria: Trilhas de auditoria, explicabilidade de modelos, rastreabilidade"
    )

    complexidade_org = get_integer_input(
        "Qual a COMPLEXIDADE ORGANIZACIONAL?",
        1, 5,
        "\n→ Complexidade: Número de stakeholders, áreas envolvidas, processos de aprovação"
    )

    return MaturityInput(
        maturidade_dados=maturidade_dados,
        compliance=compliance,
        auditoria=auditoria,
        complexidade_org=complexidade_org
    )


def run_estimation() -> EstimationResult:
    """
    Run the complete estimation flow.

    Returns:
        EstimationResult with all calculated values
    """
    print_welcome()

    project_input = collect_project_inputs()

    category, project_score = classify_project(project_input)
    print(f"\n✓ Projeto classificado como: {category.upper()}")
    print(f"  {get_category_description(category)}")

    maturity_input = collect_maturity_inputs()

    multiplier, maturity_score = calculate_maturity_multiplier(maturity_input)
    print(f"\n✓ Multiplicador de complexidade: {multiplier:.2f}x")
    print(f"  {get_maturity_level_description(multiplier)}")

    price_range = estimate_project_price(category, multiplier)

    result = EstimationResult(
        category=category,
        maturity_multiplier=multiplier,
        price_range=price_range,
        project_score=project_score,
        maturity_score=maturity_score
    )

    return result


def display_result(result: EstimationResult, maturity_input: MaturityInput) -> None:
    """
    Display the final estimation result with detailed report.

    Args:
        result: The estimation result to display
        maturity_input: The maturity input for generating recommendations
    """
    print(result.to_report())

    print(get_pricing_explanation(result.category, result.maturity_multiplier))

    recommendations = get_recommendation(maturity_input)
    if recommendations:
        print("\n" + "=" * 70)
        print(recommendations)
        print("=" * 70)


def main() -> None:
    """Main entry point for the CLI application."""
    try:
        maturity_input_cache = None

        while True:
            result = run_estimation()

            if hasattr(result, '__dict__'):
                display_result(result, maturity_input_cache or MaturityInput(3, 3, 3, 3))

            print("\n" + "=" * 70)
            repeat = input("\nDeseja fazer outra estimativa? (s/N): ").strip().lower()

            if repeat not in ['s', 'sim', 'y', 'yes']:
                print("\nObrigado por usar o Agente de Precificação de Projetos de IA!")
                print("=" * 70 + "\n")
                break

    except KeyboardInterrupt:
        print("\n\nOperação cancelada pelo usuário.")
        print("=" * 70 + "\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n⚠ Erro inesperado: {e}")
        print("Por favor, reporte este erro para suporte técnico.")
        sys.exit(1)


if __name__ == "__main__":
    main()
