# ScopeZero - Gerador de Propostas Comerciais de Discovery

Sistema web profissional para geração de propostas comerciais da **Fase 0 – Discovery** de projetos de Inteligência Artificial.

## 📋 Sobre o Projeto

O ScopeZero é uma aplicação web completa que transforma o processo de criação de propostas comerciais de Discovery em um fluxo automatizado e profissional. O sistema calcula automaticamente tier, investimento, prazo e gera um texto completo de proposta comercial usando Inteligência Artificial.

## 🏗️ Arquitetura

O projeto é composto por:

- **Backend**: FastAPI (Python) - API REST para processamento e geração de propostas
- **Frontend**: React + TypeScript - Interface web moderna e responsiva
- **LLM Integration**: Integração com Google Gemini para geração de texto de proposta

### Versões Disponíveis

O ScopeZero possui duas versões da API:

1. **Versão Padrão** (`POST /proposal/discovery`): Versão original com cálculos determinísticos e geração de proposta via LLM
2. **Versão Agentic** (`POST /proposal/discovery/agentic`): Nova versão com arquitetura multi-agent usando LangChain

#### Arquitetura Agentic (Multi-Agent)

A versão agentic utiliza um **Agent Orquestrador** que coordena múltiplos **Agents Especializados**:

```
Orquestrador Agent
├── Analysis Agent (Análise e Validação)
│   ├── Validação de consistência de parâmetros
│   ├── Análise de contexto do segmento
│   └── Geração de insights inteligentes
├── Calculation Agent (Cálculos Inteligentes)
│   ├── Cálculo de tier com raciocínio explicável
│   ├── Ajustes contextuais baseados em insights
│   └── Justificativas detalhadas
└── Proposal Agent (Geração de Proposta)
    ├── Context Agent (Contexto e Objetivo)
    ├── Scope Agent (Escopo e Entregáveis)
    ├── Methodology Agent (Metodologia)
    └── Timeline Agent (Cronograma)
```

**Melhorias da Versão Agentic:**

- **Análise Inteligente**: Validação contextual, identificação de padrões e sugestões de refinamento
- **Cálculos Sofisticados**: Raciocínio explicável, ajustes contextuais e justificativas detalhadas
- **Geração Personalizada**: Seções geradas por agents especializados, maior personalização e consistência

A versão padrão permanece 100% funcional e disponível para uso.

## 📁 Estrutura do Projeto

```
ScopeZero/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI app principal
│   │   ├── models.py            # Modelos Pydantic
│   │   ├── routers/             # Routers da API
│   │   │   ├── __init__.py
│   │   │   └── agentic.py       # Router versão agentic
│   │   └── logic/
│   │       ├── __init__.py
│   │       ├── discovery.py     # Lógica de cálculo
│   │       └── parameter_mapper.py  # Mapeamento de parâmetros
│   ├── agents/                  # Agents especializados (versão agentic)
│   │   ├── __init__.py
│   │   ├── orchestrator.py      # Agent orquestrador
│   │   ├── analysis_agent.py    # Agent de análise
│   │   ├── calculation_agent.py # Agent de cálculos
│   │   ├── proposal_agent.py    # Agent coordenador de proposta
│   │   ├── tools/               # Ferramentas para agents
│   │   │   ├── validation_tools.py
│   │   │   ├── calculation_tools.py
│   │   │   └── knowledge_tools.py
│   │   ├── prompts/             # Prompts especializados
│   │   │   ├── analysis_prompts.py
│   │   │   ├── calculation_prompts.py
│   │   │   └── proposal_prompts.py
│   │   └── proposal_specialists/ # Sub-agents especializados
│   │       ├── context_agent.py
│   │       ├── scope_agent.py
│   │       ├── methodology_agent.py
│   │       └── timeline_agent.py
│   └── utils/
│       ├── __init__.py
│       └── proposal_generator.py  # Geração de proposta via LLM (versão padrão)
├── frontend/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   ├── components/
│   │   │   ├── DiscoveryForm.tsx
│   │   │   └── ProposalOutput.tsx
│   │   └── services/
│   │       └── api.ts
│   ├── package.json
│   ├── tsconfig.json
│   └── vite.config.ts
├── src/                          # Código original do CLI (reutilizado)
├── requirements.txt
└── README.md
```

## 🚀 Instalação e Configuração

### Pré-requisitos

- Python 3.8 ou superior
- Node.js 18 ou superior
- npm ou yarn
- Chave de API do Google Gemini (já configurada no arquivo .env)
- LangChain e dependências (instaladas automaticamente via requirements.txt)

### Backend

1. **Instalar dependências Python:**

```bash
# Criar ambiente virtual (recomendado)
python -m venv venv

# Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/Scripts/activate

# Instalar dependências
pip install -r requirements.txt
```

2. **Configurar API Key do Google Gemini:**

O arquivo `.env` já contém a chave de API configurada. Se precisar alterar ou configurar manualmente:

```bash
# Windows (PowerShell):
$env:GOOGLE_GEMINI_API_KEY="sua-chave-aqui"

# Windows (CMD):
set GOOGLE_GEMINI_API_KEY=sua-chave-aqui

# Linux/Mac:
export GOOGLE_GEMINI_API_KEY="sua-chave-aqui"
```

**Nota:** O arquivo `.env` está no `.gitignore` e não será commitado. Se a API key não estiver configurada, o sistema usará um template estático para gerar a proposta.

**Importante:** O arquivo `.env` já foi criado com a chave de API do Google Gemini. O sistema carrega automaticamente as variáveis do arquivo `.env` usando `python-dotenv`. Se preferir, você também pode configurar manualmente as variáveis de ambiente do sistema.

3. **Executar o servidor:**

```bash
# Opção 1: Usando o script helper (recomendado)
cd backend
python run_server.py

# Opção 2: Usando uvicorn diretamente (a partir do diretório raiz)
uvicorn backend.app.main:app --reload --port 8000
```

O servidor estará disponível em: `http://localhost:8000`

### Frontend

1. **Instalar dependências:**

```bash
cd frontend
npm install
```

2. **Executar o servidor de desenvolvimento:**

```bash
npm run dev
```

O frontend estará disponível em: `http://localhost:3000`

## 📖 Como Usar

### 1. Acessar a Interface Web

Abra seu navegador e acesse: `http://localhost:3000`

### 2. Preencher o Formulário

O formulário contém três seções principais:

**Dados do Cliente:**

- Nome do Cliente
- Segmento
- Tamanho da Empresa (Pequena, Média, Grande, Enterprise Regulada)
- Pessoa de Contato
- Cargo

**Informações do Projeto:**

- Ideia Inicial do Projeto

**Parâmetros de Avaliação (escala 1-5):**

- Nível de Regulação
- Importância Estratégica
- Amplitude do Escopo
- Urgência
- Maturidade em IA

### 3. Gerar Proposta

Clique no botão **"Gerar Proposta de Discovery"** e aguarde o processamento.

### 4. Visualizar Resultados

A proposta gerada incluirá:

- **Tier**: Light, Standard ou Enterprise
- **Faixa de Investimento**: Valores mínimo e máximo em R$
- **Prazo Estimado**: Número de semanas
- **Justificativa**: Explicação dos cálculos
- **Proposta Comercial Completa**: Texto formatado em markdown com:
  - Título
  - Contexto e Objetivo
  - Escopo da Fase 0 – Discovery
  - Entregáveis Detalhados
  - Metodologia de Trabalho
  - Cronograma Estimado
  - Faixa de Investimento
  - Premissas e Limitações
  - Próximos Passos

## 🔧 API Endpoints

### POST `/proposal/discovery`

Gera uma proposta comercial de Discovery (versão padrão).

**Request Body:**

```json
{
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
}
```

**Response:**

```json
{
  "tier": "standard",
  "min_investment": 15000.0,
  "max_investment": 40000.0,
  "estimated_weeks": 4,
  "justification": "...",
  "proposal_text": "# Proposta Comercial\n\n..."
}
```

### POST `/proposal/discovery/agentic`

Gera uma proposta comercial de Discovery usando arquitetura agentic (versão avançada).

**Request Body:** (mesmo formato da versão padrão)

**Response:**

```json
{
  "tier": "standard",
  "min_investment": 15000.0,
  "max_investment": 40000.0,
  "estimated_weeks": 4,
  "justification": "...",
  "proposal_text": "# Proposta Comercial\n\n...",
  "analysis_insights": "Análise identificou padrões interessantes...",
  "validation_suggestions": "Sugestão: considerar aumentar urgência...",
  "calculation_reasoning": "O cálculo considerou fatores adicionais..."
}
```

**Campos Adicionais:**

- `analysis_insights`: Insights gerados pela análise inteligente
- `validation_suggestions`: Sugestões de refinamento dos parâmetros
- `calculation_reasoning`: Raciocínio detalhado por trás dos cálculos

### GET `/health`

Endpoint de health check.

### GET `/`

Informações sobre a API.

## 🧮 Lógica de Cálculo

### Cálculo de Tier

O tier é calculado combinando:

- Tamanho da empresa (30%)
- Nível de regulação (30%)
- Importância estratégica (20%)
- Amplitude do escopo (20%)

**Classificação:**

- **Light**: Score ≤ 2.5
- **Standard**: 2.5 < Score ≤ 4.0
- **Enterprise**: Score > 4.0

### Cálculo de Investimento

Baseado na lógica existente do sistema CLI:

- Categoria: Discovery (base R$ 5.000 - R$ 20.000)
- Multiplicador de maturidade: 1.0x - 2.5x
- Ajustado por complexidade organizacional

### Cálculo de Semanas

Fórmula: `(scope_breadth + urgency) / 2 * multiplicador_tamanho`

**Multiplicadores por tamanho:**

- Pequena: 0.8x
- Média: 1.0x
- Grande: 1.2x
- Enterprise: 1.5x

**Range:** 2-8 semanas

## 🔐 Segurança e Configuração

- **CORS**: Configurado para permitir requisições do frontend (em produção, especificar origens permitidas)
- **API Key**: Armazenada via variável de ambiente (nunca commitar no código)
- **Validação**: Todos os inputs são validados via Pydantic

## 🛠️ Desenvolvimento

### Executar Testes

```bash
# Backend
pytest

# Frontend (quando implementado)
cd frontend
npm test
```

### Build de Produção

```bash
# Frontend
cd frontend
npm run build
```

Os arquivos estáticos estarão em `frontend/dist/`

## 📝 Notas Importantes

1. **Sem Banco de Dados**: O sistema não utiliza banco de dados. Todas as propostas são geradas sob demanda.

2. **Sem Autenticação**: A versão atual não possui autenticação. Em produção, considere adicionar.

3. **Extensibilidade**: O código foi estruturado para facilitar extensões futuras (PoC, Projeto Completo).

4. **LLM Opcional**: O sistema funciona sem API key do Google Gemini, usando templates estáticos.

5. **Versões Disponíveis**:

   - Versão padrão (`/proposal/discovery`): Mantida intacta e funcional
   - Versão agentic (`/proposal/discovery/agentic`): Nova versão com arquitetura multi-agent
   - Ambas as versões podem ser usadas independentemente

6. **LangChain**: A versão agentic requer LangChain. Se não disponível, os agents usam fallbacks básicos.

## 🧪 Testes

### Teste Rápido via Script

Execute o script de teste incluído:

```bash
# Certifique-se de que o servidor está rodando primeiro
cd backend
python run_server.py

# Em outro terminal, execute os testes
python test_api.py
```

### Teste Manual via cURL

```bash
# Health check
curl http://localhost:8000/health

# Versão padrão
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
    "initial_idea": "Sistema de recomendação",
    "contact_person": "João Silva",
    "contact_role": "CTO"
  }'

# Versão agentic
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
    "initial_idea": "Sistema de recomendação",
    "contact_person": "João Silva",
    "contact_role": "CTO"
  }'
```

### Documentação Interativa

Acesse a documentação Swagger em: `http://localhost:8000/docs`

Para mais detalhes sobre testes, consulte [TESTING.md](TESTING.md)

## 🐛 Troubleshooting

### Erro de conexão com backend

- Verifique se o backend está rodando em `http://localhost:8000`
- Verifique as configurações de CORS no backend
- Verifique o console do navegador para erros de CORS

### Erro ao gerar proposta com LLM

- Verifique se a variável de ambiente `GOOGLE_GEMINI_API_KEY` está configurada
- O sistema automaticamente usa template estático se houver erro ou se a API key não estiver disponível

### Erro de importação no backend

- Certifique-se de estar executando a partir do diretório correto
- Verifique se o Python path inclui o diretório raiz do projeto

### Erro: "ModuleNotFoundError: No module named 'langchain'"

```bash
pip install langchain langchain-google-genai
```

### Erro ao testar versão agentic

- Verifique se todas as dependências estão instaladas: `pip install -r requirements.txt`
- O sistema funciona sem LangChain usando fallbacks básicos
- Verifique os logs do servidor para erros específicos

## 📄 Licença

Este projeto é de uso interno.

## 👥 Contribuição

Para contribuir com o projeto, siga as boas práticas de código e documentação.

---

**Desenvolvido com ❤️ para facilitar a criação de propostas comerciais profissionais de Discovery.**
