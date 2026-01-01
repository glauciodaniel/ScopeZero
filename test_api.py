#!/usr/bin/env python3
"""
Script de teste rápido para API do ScopeZero.
Testa tanto a versão padrão quanto a versão agentic.
"""
import requests
import json
import sys

API_BASE = "http://localhost:8000"

# Payload de teste
payload = {
    "client_name": "TechCorp",
    "client_segment": "Varejo",
    "company_size": "media",
    "regulation_level": 3,
    "strategic_importance": 4,
    "scope_breadth": 3,
    "urgency": 2,
    "ai_maturity": 2,
    "initial_idea": "Sistema de recomendação para e-commerce usando IA",
    "contact_person": "João Silva",
    "contact_role": "CTO"
}


def test_health():
    """Testa o endpoint de health check."""
    print("=== Testando Health Check ===")
    try:
        response = requests.get(f"{API_BASE}/health", timeout=5)
        if response.status_code == 200:
            print("✓ Health check OK")
            print(f"  Response: {response.json()}")
            return True
        else:
            print(f"✗ Health check falhou: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("✗ Erro: Servidor não está rodando!")
        print("  Execute: cd backend && python run_server.py")
        return False
    except Exception as e:
        print(f"✗ Erro: {e}")
        return False


def test_standard_version():
    """Testa a versão padrão."""
    print("\n=== Testando Versão Padrão ===")
    try:
        response = requests.post(
            f"{API_BASE}/proposal/discovery",
            json=payload,
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✓ Versão padrão OK")
            print(f"  Tier: {result['tier']}")
            print(f"  Investimento: R$ {result['min_investment']:,.2f} - R$ {result['max_investment']:,.2f}")
            print(f"  Prazo: {result['estimated_weeks']} semanas")
            print(f"  Proposta gerada: {len(result['proposal_text'])} caracteres")
            return True
        else:
            print(f"✗ Erro: {response.status_code}")
            print(f"  {response.text}")
            return False
    except Exception as e:
        print(f"✗ Erro: {e}")
        return False


def test_agentic_version():
    """Testa a versão agentic."""
    print("\n=== Testando Versão Agentic ===")
    try:
        response = requests.post(
            f"{API_BASE}/proposal/discovery/agentic",
            json=payload,
            timeout=60  # Mais tempo para agents
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✓ Versão agentic OK")
            print(f"  Tier: {result['tier']}")
            print(f"  Investimento: R$ {result['min_investment']:,.2f} - R$ {result['max_investment']:,.2f}")
            print(f"  Prazo: {result['estimated_weeks']} semanas")
            print(f"  Proposta gerada: {len(result['proposal_text'])} caracteres")
            print(f"\n  Insights ({len(result['analysis_insights'])} chars):")
            print(f"    {result['analysis_insights'][:150]}...")
            print(f"\n  Raciocínio ({len(result['calculation_reasoning'])} chars):")
            print(f"    {result['calculation_reasoning'][:150]}...")
            if result.get('validation_suggestions'):
                print(f"\n  Sugestões: {result['validation_suggestions'][:100]}...")
            return True
        else:
            print(f"✗ Erro: {response.status_code}")
            print(f"  {response.text}")
            return False
    except Exception as e:
        print(f"✗ Erro: {e}")
        return False


def main():
    """Executa todos os testes."""
    print("🧪 Testando ScopeZero API\n")
    
    results = []
    
    # Teste 1: Health check
    results.append(("Health Check", test_health()))
    
    if not results[0][1]:
        print("\n⚠️  Servidor não está rodando. Execute primeiro:")
        print("   cd backend && python run_server.py")
        sys.exit(1)
    
    # Teste 2: Versão padrão
    results.append(("Versão Padrão", test_standard_version()))
    
    # Teste 3: Versão agentic
    results.append(("Versão Agentic", test_agentic_version()))
    
    # Resumo
    print("\n" + "="*50)
    print("📊 RESUMO DOS TESTES")
    print("="*50)
    
    for name, passed in results:
        status = "✓ PASSOU" if passed else "✗ FALHOU"
        print(f"{name:20} {status}")
    
    all_passed = all(result[1] for result in results)
    
    if all_passed:
        print("\n✅ Todos os testes passaram!")
        sys.exit(0)
    else:
        print("\n❌ Alguns testes falharam.")
        sys.exit(1)


if __name__ == "__main__":
    main()

