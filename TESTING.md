# Guia de Testes - ScopeZero

Este guia mostra como testar tanto a versão padrão quanto a versão agentic do ScopeZero.

## 📋 Pré-requisitos

1. **Instalar dependências:**
```bash
pip install -r requirements.txt
```

2. **Configurar API Key (opcional):**
```bash
# Criar arquivo .env na raiz do projeto
echo "GOOGLE_GEMINI_API_KEY=sua-chave-aqui" > .env
```

**Nota:** O sistema funciona sem API key, usando templates estáticos como fallback.

## 🚀 Iniciar o Servidor

```bash
# Opção 1: Usando script helper
cd backend
python run_server.py

# Opção 2: Usando uvicorn diretamente
uvicorn backend.app.main:app --reload --port 8000
```

O servidor estará disponível em: `http://localhost:8000`

## 🧪 Testes via API

### 1. Teste de Health Check

```bash
curl http://localhost:8000/health
```

**Resposta esperada:**
```json
{"status": "healthy"}
```

### 2. Teste da Versão Padrão

```bash
curl -X POST "http://localhost:8000/proposal/discovery" \
  -H "Content-Type: application/json" \
  -d '{
    "client_name": "Empresa XYZ",
    "client_segment": "Varejo",
    "company_size": "media",
    "regulation_level": 3,
    "strategic_importance": 4,
    "scope_breadth": 3,
    "urgency": 2,
    "ai_maturity": 2,
    "initial_idea": "Sistema de recomendação para e-commerce",
    "contact_person": "João Silva",
    "contact_role": "CTO"
  }'
```

### 3. Teste da Versão Agentic

```bash
curl -X POST "http://localhost:8000/proposal/discovery/agentic" \
  -H "Content-Type: application/json" \
  -d '{
    "client_name": "Empresa XYZ",
    "client_segment": "Varejo",
    "company_size": "media",
    "regulation_level": 3,
    "strategic_importance": 4,
    "scope_breadth": 3,
    "urgency": 2,
    "ai_maturity": 2,
    "initial_idea": "Sistema de recomendação para e-commerce",
    "contact_person": "João Silva",
    "contact_role": "CTO"
  }'
```

**Diferença:** A versão agentic retorna campos adicionais:
- `analysis_insights`: Insights da análise
- `validation_suggestions`: Sugestões de refinamento
- `calculation_reasoning`: Raciocínio detalhado dos cálculos

### 4. Teste com Python (requests)

Crie um arquivo `test_api.py`:

```python
import requests
import json

# Dados de teste
payload = {
    "client_name": "TechCorp",
    "client_segment": "Saúde",
    "company_size": "grande",
    "regulation_level": 4,
    "strategic_importance": 5,
    "scope_breadth": 4,
    "urgency": 3,
    "ai_maturity": 3,
    "initial_idea": "Sistema de análise de imagens médicas com IA",
    "contact_person": "Maria Santos",
    "contact_role": "Diretora de Inovação"
}

# Teste versão padrão
print("=== Testando Versão Padrão ===")
response = requests.post(
    "http://localhost:8000/proposal/discovery",
    json=payload
)
print(f"Status: {response.status_code}")
print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

# Teste versão agentic
print("\n=== Testando Versão Agentic ===")
response = requests.post(
    "http://localhost:8000/proposal/discovery/agentic",
    json=payload
)
print(f"Status: {response.status_code}")
result = response.json()
print(f"Tier: {result['tier']}")
print(f"Investimento: R$ {result['min_investment']:,.2f} - R$ {result['max_investment']:,.2f}")
print(f"Prazo: {result['estimated_weeks']} semanas")
print(f"\nInsights: {result['analysis_insights'][:200]}...")
print(f"\nRaciocínio: {result['calculation_reasoning'][:200]}...")
```

Execute:
```bash
python test_api.py
```

## 🌐 Testes via Frontend

1. **Iniciar o frontend:**
```bash
cd frontend
npm install
npm run dev
```

2. **Acessar:** `http://localhost:3000`

3. **Preencher o formulário** e clicar em "Gerar Proposta de Discovery"

**Nota:** O frontend atual usa a versão padrão. Para testar a versão agentic, você precisaria atualizar `frontend/src/services/api.ts` para usar o endpoint `/proposal/discovery/agentic`.

## 🧪 Testes Unitários

### Executar testes existentes:

```bash
# Usando pytest
pytest

# Ou usando o script de testes
python run_tests.py
```

### Criar novos testes para agents:

Crie `tests/test_agents.py`:

```python
import pytest
import sys
from pathlib import Path

# Adicionar paths
root_dir = Path(__file__).parent.parent
sys.path.insert(0, str(root_dir))
sys.path.insert(0, str(root_dir / "backend"))

from app.models import DiscoveryRequest
from agents.orchestrator import orchestrate_discovery_proposal
from agents.analysis_agent import analyze_request
from agents.calculation_agent import calculate_with_reasoning


def test_analysis_agent():
    """Testa o Analysis Agent."""
    request = DiscoveryRequest(
        client_name="Test Corp",
        client_segment="Varejo",
        company_size="media",
        regulation_level=3,
        strategic_importance=4,
        scope_breadth=3,
        urgency=2,
        ai_maturity=2,
        initial_idea="Test project",
        contact_person="Test Person",
        contact_role="CTO"
    )
    
    insights, suggestions = analyze_request(request)
    
    assert isinstance(insights, str)
    assert len(insights) > 0
    assert isinstance(suggestions, str)


def test_calculation_agent():
    """Testa o Calculation Agent."""
    request = DiscoveryRequest(
        client_name="Test Corp",
        client_segment="Varejo",
        company_size="media",
        regulation_level=3,
        strategic_importance=4,
        scope_breadth=3,
        urgency=2,
        ai_maturity=2,
        initial_idea="Test project",
        contact_person="Test Person",
        contact_role="CTO"
    )
    
    calculations, reasoning = calculate_with_reasoning(request, "Test insights")
    
    assert "tier" in calculations
    assert "min_investment" in calculations
    assert "max_investment" in calculations
    assert "estimated_weeks" in calculations
    assert isinstance(reasoning, str)


def test_orchestrator():
    """Testa o Orquestrador completo."""
    request = DiscoveryRequest(
        client_name="Test Corp",
        client_segment="Varejo",
        company_size="media",
        regulation_level=3,
        strategic_importance=4,
        scope_breadth=3,
        urgency=2,
        ai_maturity=2,
        initial_idea="Test project",
        contact_person="Test Person",
        contact_role="CTO"
    )
    
    result = orchestrate_discovery_proposal(request)
    
    assert "tier" in result
    assert "min_investment" in result
    assert "max_investment" in result
    assert "estimated_weeks" in result
    assert "proposal_text" in result
    assert "analysis_insights" in result
    assert "validation_suggestions" in result
    assert "calculation_reasoning" in result
```

## 📊 Comparação de Versões

### Teste Comparativo

Crie `test_comparison.py`:

```python
import requests
import json

payload = {
    "client_name": "Empresa Teste",
    "client_segment": "Financeiro",
    "company_size": "grande",
    "regulation_level": 4,
    "strategic_importance": 5,
    "scope_breadth": 4,
    "urgency": 3,
    "ai_maturity": 3,
    "initial_idea": "Sistema de detecção de fraudes",
    "contact_person": "Test User",
    "contact_role": "CTO"
}

# Versão padrão
print("=== VERSÃO PADRÃO ===")
response1 = requests.post("http://localhost:8000/proposal/discovery", json=payload)
result1 = response1.json()
print(f"Tier: {result1['tier']}")
print(f"Investimento: R$ {result1['min_investment']:,.2f} - R$ {result1['max_investment']:,.2f}")
print(f"Prazo: {result1['estimated_weeks']} semanas")

# Versão agentic
print("\n=== VERSÃO AGENTIC ===")
response2 = requests.post("http://localhost:8000/proposal/discovery/agentic", json=payload)
result2 = response2.json()
print(f"Tier: {result2['tier']}")
print(f"Investimento: R$ {result2['min_investment']:,.2f} - R$ {result2['max_investment']:,.2f}")
print(f"Prazo: {result2['estimated_weeks']} semanas")
print(f"\nInsights:\n{result2['analysis_insights']}")
print(f"\nRaciocínio:\n{result2['calculation_reasoning']}")
```

## 🔍 Verificações Importantes

### 1. Verificar se o servidor está rodando:
```bash
curl http://localhost:8000/
```

### 2. Verificar documentação interativa:
Acesse: `http://localhost:8000/docs` (Swagger UI)

### 3. Verificar se LangChain está instalado:
```bash
python -c "import langchain; print('LangChain OK')"
```

### 4. Testar sem API Key (fallback):
Remova ou renomeie o arquivo `.env` e teste novamente. O sistema deve usar templates estáticos.

## 🐛 Troubleshooting

### Erro: "ModuleNotFoundError: No module named 'langchain'"
```bash
pip install langchain langchain-google-genai
```

### Erro: "ImportError: cannot import name 'agentic'"
Verifique se o arquivo `backend/app/routers/agentic.py` existe e está correto.

### Erro: "GOOGLE_GEMINI_API_KEY not found"
O sistema funciona sem API key usando fallbacks. Se quiser usar LLM, configure a chave no `.env`.

### Erro de CORS no frontend
Verifique se o backend está rodando em `http://localhost:8000` e o frontend em `http://localhost:3000`.

## 📝 Exemplos de Payloads

### Caso 1: Empresa Pequena, Baixa Complexidade
```json
{
  "client_name": "StartupXYZ",
  "client_segment": "Varejo",
  "company_size": "pequena",
  "regulation_level": 1,
  "strategic_importance": 2,
  "scope_breadth": 2,
  "urgency": 3,
  "ai_maturity": 1,
  "initial_idea": "Chatbot para atendimento ao cliente",
  "contact_person": "João",
  "contact_role": "CEO"
}
```

### Caso 2: Empresa Grande, Alta Regulação
```json
{
  "client_name": "BancoCorp",
  "client_segment": "Financeiro",
  "company_size": "enterprise_regulada",
  "regulation_level": 5,
  "strategic_importance": 5,
  "scope_breadth": 5,
  "urgency": 2,
  "ai_maturity": 4,
  "initial_idea": "Sistema de análise de risco de crédito",
  "contact_person": "Maria",
  "contact_role": "Diretora de Tecnologia"
}
```

### Caso 3: Empresa Média, Complexidade Média
```json
{
  "client_name": "MedCorp",
  "client_segment": "Saúde",
  "company_size": "media",
  "regulation_level": 4,
  "strategic_importance": 4,
  "scope_breadth": 3,
  "urgency": 3,
  "ai_maturity": 2,
  "initial_idea": "Sistema de triagem de pacientes",
  "contact_person": "Carlos",
  "contact_role": "CTO"
}
```

## ✅ Checklist de Testes

- [ ] Health check funciona
- [ ] Versão padrão retorna resposta válida
- [ ] Versão agentic retorna resposta válida
- [ ] Versão agentic inclui campos adicionais (insights, suggestions, reasoning)
- [ ] Frontend consegue se conectar ao backend
- [ ] Testes unitários passam
- [ ] Sistema funciona sem API key (fallback)
- [ ] Sistema funciona com API key (LLM)

