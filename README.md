# Agente de Precificação de Projetos de IA - Versão 0

Sistema modular em Python para classificação de projetos de IA, avaliação de maturidade organizacional e geração de estimativas financeiras baseadas em regras claras de negócio.

## Visão Geral

Este agente implementa uma fundação sólida e local para precificação de projetos de IA, seguindo princípios de Clean Architecture e type hinting rigoroso. A Versão 0 foca na lógica de negócios pura, sem dependências de LLMs ou integrações externas.

### Funcionalidades

1. **Classificação de Projetos**: Determina se o projeto é Discovery, PoC ou Projeto Completo
2. **Avaliação de Maturidade**: Calcula multiplicador baseado na complexidade organizacional
3. **Estimativa Financeira**: Gera faixa de preço ajustada pela maturidade organizacional

## Requisitos

- Python 3.11 ou superior
- pip (gerenciador de pacotes Python)

## Instalação

1. Clone ou baixe este repositório

2. (Opcional) Crie um ambiente virtual:
```bash
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

## Uso

### Interface de Linha de Comando (CLI)

Execute o agente de forma interativa:

```bash
python -m src.main
```

O sistema irá guiá-lo através de duas etapas:

#### Etapa 1: Classificação do Projeto
Responda 4 perguntas usando escala de 1-3:
- **Impacto**: Impacto esperado no negócio (1=Baixo, 2=Médio, 3=Alto)
- **Clareza**: Clareza de requisitos e objetivos (1=Baixo, 2=Médio, 3=Alto)
- **Escopo**: Tamanho e complexidade técnica (1=Baixo, 2=Médio, 3=Alto)
- **Urgência**: Sensibilidade ao tempo (1=Baixo, 2=Médio, 3=Alto)

#### Etapa 2: Avaliação de Maturidade
Responda 4 perguntas usando escala de 1-5:
- **Maturidade de Dados**: Infraestrutura e qualidade (1=Ad-hoc ... 5=Otimizado)
- **Compliance**: Governança regulatória (1=Ad-hoc ... 5=Otimizado)
- **Auditoria**: Capacidade de transparência (1=Ad-hoc ... 5=Otimizado)
- **Complexidade Organizacional**: Stakeholders e processos (1=Ad-hoc ... 5=Otimizado)

### Exemplo de Uso

```bash
$ python -m src.main

======================================================================
 AGENTE DE PRECIFICAÇÃO DE PROJETOS DE IA - VERSÃO 0
======================================================================

Bem-vindo ao sistema de estimativa de preços para projetos de IA.
Este agente irá:
  1. Classificar seu projeto (Discovery, PoC ou Projeto Completo)
  2. Avaliar a maturidade organizacional
  3. Gerar uma estimativa de preço personalizada

----------------------------------------------------------------------

======================================================================
 ETAPA 1: CLASSIFICAÇÃO DO PROJETO
======================================================================

...
```

## Estrutura do Projeto

```
.
├── src/
│   ├── __init__.py          # Inicialização do pacote
│   ├── models.py            # Dataclasses para inputs e outputs
│   ├── classification.py    # Lógica de classificação do projeto
│   ├── org_maturity.py      # Cálculo do multiplicador de maturidade
│   ├── estimation.py        # Cálculo final de preço
│   └── main.py             # Interface CLI e orquestração
├── tests/
│   ├── __init__.py
│   └── test_core.py        # Testes unitários com pytest
├── requirements.txt         # Dependências do projeto
└── README.md               # Este arquivo
```

## Lógica de Negócio

### 1. Classificação de Projetos

**Entrada**: 4 dimensões em escala 1-3

**Lógica**: Sistema de pontuação ponderada
- Impacto: 30%
- Clareza: 25%
- Escopo: 25%
- Urgência: 20%

**Saída**: Categoria baseada no score
- **Discovery** (≤ 1.7): Fase exploratória, definição de requisitos
- **PoC** (1.7 - 2.4): Validação técnica, demonstração de valor
- **Project** (> 2.4): Implementação completa, operacionalização

### 2. Avaliação de Maturidade

**Entrada**: 4 dimensões em escala 1-5 (inspirado em NIST AI RMF e ISO 42001)

**Lógica**: Score ponderado
- Maturidade de Dados: 30%
- Compliance: 30%
- Auditoria: 20%
- Complexidade Organizacional: 20%

**Saída**: Multiplicador de 1.0 a 2.5
- 1.0-1.3: Baixa complexidade (startup, governança mínima)
- 1.3-1.7: Média-baixa (organização crescente)
- 1.7-2.0: Média (organização estabelecida)
- 2.0-2.3: Média-alta (grande organização)
- 2.3-2.5: Alta (enterprise/regulado)

### 3. Estimativa de Preço

**Faixas Base** (antes do multiplicador):
- **Discovery**: R$ 5.000 - R$ 20.000
- **PoC**: R$ 15.000 - R$ 60.000
- **Project**: R$ 50.000 - R$ 250.000

**Cálculo Final**:
```
Preço Final = Preço Base × Multiplicador de Maturidade
```

O multiplicador ajusta o preço para refletir:
- Requisitos de governança e compliance
- Complexidade da infraestrutura de dados
- Necessidades de auditoria e transparência
- Overhead de coordenação organizacional

## Testes

Execute os testes unitários:

```bash
pytest tests/ -v
```

Execute com cobertura:

```bash
pytest tests/ --cov=src --cov-report=html
```

Os testes cobrem:
- Validação de inputs
- Lógica de classificação
- Cálculo de multiplicadores
- Estimativa de preços
- Casos extremos e boundaries
- Workflow completo de ponta a ponta

## Características Técnicas

### Clean Architecture
- Separação clara de responsabilidades
- Módulos independentes e testáveis
- Funções puras sem efeitos colaterais
- Lógica de negócio isolada de I/O

### Type Safety
- Type hints rigorosos em todas as funções
- Dataclasses com validação automática
- Literal types para categorias
- Validação de ranges em tempo de execução

### Code Quality
- Docstrings detalhadas (Google style)
- Nomenclatura clara e descritiva
- Seguindo PEP 8
- Comentários explicativos em lógica complexa

## Exemplos de Cenários

### Cenário 1: Startup Explorando IA
```
Inputs:
  Projeto: impacto=1, clareza=1, escopo=1, urgencia=2
  Maturidade: dados=1, compliance=1, auditoria=1, complexidade=1

Resultado:
  Categoria: Discovery
  Multiplicador: 1.0x
  Faixa: R$ 5.000,00 - R$ 20.000,00
```

### Cenário 2: Empresa Média Validando Solução
```
Inputs:
  Projeto: impacto=2, clareza=2, escopo=2, urgencia=2
  Maturidade: dados=3, compliance=3, auditoria=2, complexidade=3

Resultado:
  Categoria: PoC
  Multiplicador: 1.7x
  Faixa: R$ 25.500,00 - R$ 102.000,00
```

### Cenário 3: Enterprise com Alto Compliance
```
Inputs:
  Projeto: impacto=3, clareza=3, escopo=3, urgencia=3
  Maturidade: dados=5, compliance=5, auditoria=5, complexidade=5

Resultado:
  Categoria: Project
  Multiplicador: 2.5x
  Faixa: R$ 125.000,00 - R$ 625.000,00
```

## Roadmap Futuro

Esta é a **Versão 0** - fundação para expansões futuras:

### Versão 1: Inteligência Aumentada
- [ ] Integração com LLMs para análise de descrições textuais
- [ ] Extração automática de requisitos de documentos
- [ ] Geração de relatórios detalhados em linguagem natural

### Versão 2: Dados Históricos
- [ ] Banco de dados de projetos anteriores
- [ ] Machine learning para refinamento de estimativas
- [ ] Análise de tendências e padrões

### Versão 3: Integrações
- [ ] API REST para integração com sistemas externos
- [ ] Interface web responsiva
- [ ] Exportação para Excel/PDF
- [ ] Integração com ferramentas de gestão de projetos

### Versão 4: Governança Avançada
- [ ] Templates de compliance por indústria
- [ ] Checklists de auditoria automatizados
- [ ] Recomendações de frameworks (NIST, ISO, etc.)

## Suporte e Contribuição

Para reportar bugs ou sugerir melhorias, abra uma issue no repositório.

## Licença

Este projeto está em desenvolvimento interno. Todos os direitos reservados.

## Autores

Desenvolvido por Arquitetos de Software Sênior especializados em IA e Clean Architecture.

---

**Versão**: 0.1.0
**Data**: Novembro 2025
**Python**: 3.11+
