# ScopeZero - Gerador de Propostas Comerciais de Discovery

Sistema web profissional para geração de propostas comerciais da **Fase 0 – Discovery** de projetos de Inteligência Artificial.

## 📋 Sobre o Projeto

O ScopeZero é uma aplicação web completa que transforma o processo de criação de propostas comerciais de Discovery em um fluxo automatizado e profissional. O sistema calcula automaticamente tier, investimento, prazo e gera um texto completo de proposta comercial usando Inteligência Artificial.

## 🏗️ Arquitetura

O projeto é composto por:

- **Backend**: FastAPI (Python) - API REST para processamento e geração de propostas
- **Frontend**: React + TypeScript - Interface web moderna e responsiva
- **LLM Integration**: Integração com OpenAI para geração de texto de proposta

## 📁 Estrutura do Projeto

```
ScopeZero/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI app principal
│   │   ├── models.py            # Modelos Pydantic
│   │   └── logic/
│   │       ├── __init__.py
│   │       ├── discovery.py     # Lógica de cálculo
│   │       └── parameter_mapper.py  # Mapeamento de parâmetros
│   └── utils/
│       ├── __init__.py
│       └── proposal_generator.py  # Geração de proposta via LLM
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

### Backend

1. **Instalar dependências Python:**

```bash
# Criar ambiente virtual (recomendado)
python -m venv venv

# Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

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

Gera uma proposta comercial de Discovery.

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

4. **LLM Opcional**: O sistema funciona sem API key da OpenAI, usando templates estáticos.

## 🐛 Troubleshooting

### Erro de conexão com backend

- Verifique se o backend está rodando em `http://localhost:8000`
- Verifique as configurações de CORS no backend
- Verifique o console do navegador para erros de CORS

### Erro ao gerar proposta com LLM

- Verifique se a variável de ambiente `OPENAI_API_KEY` está configurada
- O sistema automaticamente usa template estático se houver erro

### Erro de importação no backend

- Certifique-se de estar executando a partir do diretório correto
- Verifique se o Python path inclui o diretório raiz do projeto

## 📄 Licença

Este projeto é de uso interno.

## 👥 Contribuição

Para contribuir com o projeto, siga as boas práticas de código e documentação.

---

**Desenvolvido com ❤️ para facilitar a criação de propostas comerciais profissionais de Discovery.**
