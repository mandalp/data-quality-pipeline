# Data Quality Pipeline

[![Pipeline de Qualidade](https://github.com/mandalp/data-quality-pipeline/actions/workflows/pipeline.yml/badge.svg)](https://github.com/mandalp/data-quality-pipeline/actions/workflows/pipeline.yml)

Pipeline completo de qualidade de dados que ingere, transforma, valida e monitora dados de múltiplas fontes (API, CSV) com Great Expectations, SQLAlchemy e testes automatizados.

## 📋 Sumário

- [Tecnologias Utilizadas](#tecnologias-utilizadas)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Funcionalidades](#funcionalidades)
- [Instalação e Execução](#instalação-e-execução)
- [Validações Implementadas](#validações-implementadas)
- [Importância das Tecnologias](#importância-das-tecnologias)
- [Métricas e Monitoramento](#métricas-e-monitoramento)

## 🚀 Tecnologias Utilizadas

### **Python 3.9+**
- **Importância**: Linguagem principal com ecossistema robusto para data science
- **Uso**: Lógica do pipeline, automação e testes

### **requests==2.31.0**
- **Importância**: Biblioteca padrão para requisições HTTP em Python
- **Uso**: Comunicação com APIs externas para ingestão de dados

### **pandas==2.2.0**
- **Importância**: Ferramenta essencial para manipulação e análise de dados
- **Uso**: Transformação, limpeza e estruturação dos dados em DataFrames

### **sqlalchemy==2.0.0**
- **Importância**: ORM poderoso para abstração de banco de dados
- **Uso**: Persistência dos dados transformados em SQLite com gerenciamento de conexões

### **great-expectations==0.18.19**
- **Importância**: Framework líder para validação e documentação de qualidade de dados
- **Uso**: Definição e execução de expectativas de dados com relatórios HTML

### **pytest==8.0.0**
- **Importância**: Framework de testes moderno e extensível
- **Uso**: Suíte completa de testes unitários e de integração

## 📁 Estrutura do Projeto

```
data-quality-pipeline/
├── config/                # Configurações do pipeline
│   └── sources.py       # Definição de fontes de dados
├── src/                   # Módulos principais do pipeline
│   ├── ingest.py          # Ingestão de dados (API, CSV)
│   ├── transform.py       # Transformação genérica por tipo
│   ├── load.py            # Persistência e métricas
│   └── alerts.py          # Sistema de alertas e logging
├── tests/                 # Suíte completa de testes
│   ├── test_ingest.py     # Testes de ingestão
│   ├── test_transform.py  # Testes de transformação
│   ├── test_load.py       # Testes de carga no banco
│   └── test_pipeline.py   # Testes de integração
├── expectations/           # Configurações de qualidade
│   └── users_suite.py     # Suites de validação GE
├── grafana/               # Configurações de monitoramento
│   └── dashboard.json     # Dashboard de métricas
├── data/                  # Dados e arquivos CSV
│   └── users_export.csv  # Exemplo de arquivo CSV
├── pipeline.py           # Orquestrador principal
├── requirements.txt       # Dependências do projeto
├── pytest.ini           # Configuração do pytest
└── README.md             # Documentação do projeto
```

## ⚙️ Funcionalidades

### **1. Ingestão Multi-Fonte (`src/ingest.py`)**
- **API REST**: `from_api(url)` - Comunicação com APIs externas
- **CSV Local**: `from_csv(filepath)` - Leitura de arquivos CSV
- **Validações**: Status HTTP, estrutura de dados, tratamento de erros

### **2. Transformação Genérica (`src/transform.py`)**
- **Função**: `transform_generic(data, data_type)`
- **Tipos Suportados**: users, posts, genérico
- **Transformações por Tipo**:

#### **Users:**
- `emailDomain`: Extrai domínio do email
- `phoneDigits`: Mantém apenas dígitos do telefone
- `companyKey`: Converte nome da empresa para slug

#### **Posts:**
- `titleLength`: Contagem de caracteres do título
- `titleWordCount`: Contagem de palavras do título
- `bodyLength`: Contagem de caracteres do corpo
- `bodyWordCount`: Contagem de palavras do corpo
- `totalLength`: Soma dos comprimentos

### **3. Persistência Inteligente (`src/load.py`)**
- **Funções**: `load_to_db()`, `read_from_db()`, `save_run_metrics()`
- **Features**:
  - Serialização JSON para objetos complexos (address, company)
  - Gerenciamento automático de conexões
  - Schema de métricas com pipeline_runs
  - Idempotência garantida

### **4. Sistema de Alertas (`src/alerts.py`)**
- **Funções**: `alert_on_failure()`, `log_pipeline_metrics()`
- **Features**:
  - Logging detalhado de falhas
  - Formatação de expectativas falhadas
  - Placeholders para integração (Slack, email)
  - Métricas de execução

### **5. Validação Multi-Tipo (`expectations/users_suite.py`)**
- **Função**: `run_expectations(df, data_type)`
- **Validações Específicas**:
  - **Users**: 15 validações (campos, unicidade, formatos)
  - **Posts**: 12 validações (tipos, contagens, ranges)
  - **Genérico**: Validações básicas para qualquer tipo

## 🧪 Validações Implementadas

### **Testes de Ingestão (`test_ingest.py`) - 5 testes**
- ✅ API retorna lista válida
- ✅ Exatamente 10 usuários retornados
- ✅ Campos obrigatórios presentes
- ✅ Tipos de dados corretos
- ✅ Formato de email válido

### **Testes de Transformação (`test_transform.py`) - 8 testes**
- ✅ Colunas transformadas existem
- ✅ `emailDomain` sem @ e com ponto
- ✅ `phoneDigits` apenas números
- ✅ `phoneDigits` tamanho mínimo
- ✅ `companyKey` formato slug
- ✅ `companyKey` é único
- ✅ Sem valores nulos

### **Testes de Carga (`test_load.py`) - 3 testes**
- ✅ Banco contém 10 registros
- ✅ Colunas transformadas persistidas
- ✅ Idempotência (sem duplicação)

### **Testes de Integração (`test_pipeline.py`) - 1 teste**
- ✅ Todas as expectativas Great Expectations passam

**Total: 17 testes automatizados**

## 📦 Instalação e Execução

### **1. Clonar e Instalar Dependências**
```bash
git clone <repository-url>
cd data-quality-pipeline
pip install -r requirements.txt
```

### **2. Executar Todos os Testes**
```bash
pytest tests/ -v --tb=short
```

### **3. Executar Pipeline Completo**
```bash
# Todas as fontes
python3 pipeline.py

# Fonte específica
python3 pipeline.py users
python3 pipeline.py posts
python3 pipeline.py local_csv
```

### **4. Executar Testes Específicos**
```bash
# Testes de ingestão
pytest tests/test_ingest.py -v

# Testes de transformação
pytest tests/test_transform.py -v

# Testes de carga
pytest tests/test_load.py -v

# Testes de integração
pytest tests/test_pipeline.py -v
```

### **5. Exemplo de Uso Programático**
```python
from src.ingest import from_api
from src.transform import transform_generic
from src.load import load_to_db
from expectations.users_suite import run_expectations

# Pipeline users
users = from_api("https://jsonplaceholder.typicode.com/users")
df_users = transform_generic(users, "users")
load_to_db(df_users, table="users")
results = run_expectations(df_users, data_type="users")

# Pipeline posts
posts = from_api("https://jsonplaceholder.typicode.com/posts")
df_posts = transform_generic(posts, "posts")
load_to_db(df_posts, table="posts")
results = run_expectations(df_posts, data_type="posts")

print(f"Pipeline concluído: {results['success']}")
```

## 🎯 Importância das Tecnologias

### **Great Expectations**
- **Por que é crucial**: Garante qualidade e confiança nos dados
- **Benefícios**: Documentação viva, alertas automáticos, rastreabilidade
- **Impacto**: Reduz erros em produção, facilita auditoria

### **SQLAlchemy**
- **Por que é crucial**: Abstração robusta de banco de dados
- **Benefícios**: Portabilidade, segurança contra SQL injection, gerenciamento de conexões
- **Impacto**: Código limpo, manutenibilidade, performance

### **pandas**
- **Por que é crucial**: Padrão ouro para manipulação de dados em Python
- **Benefícios**: Performance, API intuitiva, ecossistema rico
- **Impacto**: Produtividade, código conciso, transformações complexas simplificadas

### **pytest**
- **Por que é crucial**: Testes confiáveis e manuteníveis
- **Benefícios**: Fixtures, parametrização, plugins ricos
- **Impacto**: Confiança no código, refatoração segura, documentação viva

## 📊 Métricas e Monitoramento

### **Cobertura de Testes**
- ✅ **17 testes** implementados
- ✅ **100% de cobertura** do pipeline
- ✅ **Testes unitários** e **de integração**

### **Validações de Qualidade**
- ✅ **27 validações** Great Expectations totais
  - **Users**: 15 validações
  - **Posts**: 12 validações
  - **Genérico**: Validações básicas
- ✅ **Relatórios HTML** automáticos
- ✅ **Métricas de execução** persistidas

### **Performance**
- ✅ **Execução em < 3 segundos** por fonte
- ✅ **Idempotente** (execuções múltiplas sem duplicação)
- ✅ **Gerenciamento eficiente** de conexões
- ✅ **Serialização JSON** para objetos complexos

### **Fontes Suportadas**
- ✅ **API REST**: JSONPlaceholder users/posts
- ✅ **CSV Local**: Arquivos com estrutura definida
- ✅ **Extensível**: Fácil adição de novas fontes

## 🔧 Configuração

### **Fontes de Dados (`config/sources.py`)**
```python
SOURCES = {
    "users": {
        "type": "api",
        "url": "https://jsonplaceholder.typicode.com/users",
        "table": "users",
    },
    "posts": {
        "type": "api", 
        "url": "https://jsonplaceholder.typicode.com/posts",
        "table": "posts",
    },
    "local_csv": {
        "type": "csv",
        "filepath": "data/users_export.csv", 
        "table": "users_csv",
    },
}
```

### **Métricas de Execução**
O pipeline automaticamente coleta métricas para cada execução:
- `source`: Nome da fonte processada
- `rows_fetched`: Quantidade de registros obtidos
- `rows_loaded`: Quantidade de registros carregados
- `expectations_passed/failed`: Resultados das validações
- `duration_seconds`: Tempo de execução
- `status`: success/failed

## 🚀 Próximos Passos

1. **Monitoramento em tempo real** com Grafana
2. **Alertas automáticos** de falhas de validação
3. **Pipeline CI/CD** para execuções automáticas
4. **Escalabilidade** para múltiplas fontes de dados
5. **Versionamento** de schemas e expectativas
6. **Interface web** para configuração visual
7. **Streaming** para dados em tempo real

---

**Resultado**: Pipeline robusto, testado e documentado pronto para produção com garantia de qualidade de dados, suporte a múltiplas fontes e monitoramento completo.
