# Data Quality Pipeline

Pipeline completo de qualidade de dados que ingere, transforma, valida e monitora dados da API JSONPlaceholder com Great Expectations, SQLAlchemy e testes automatizados.

## 📋 Sumário

- [Tecnologias Utilizadas](#tecnologias-utilizadas)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Funcionalidades](#funcionalidades)
- [Instalação e Execução](#instalação-e-execução)
- [Validações Implementadas](#validações-implementadas)
- [Importância das Tecnologias](#importância-das-tecnologias)

## 🚀 Tecnologias Utilizadas

### **Python 3.9+**
- **Importância**: Linguagem principal com ecossistema robusto para data science
- **Uso**: Lógica do pipeline, automação e testes

### **requests==2.31.0**
- **Importância**: Biblioteca padrão para requisições HTTP em Python
- **Uso**: Comunicação com a API JSONPlaceholder para ingestão de dados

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
├── src/                    # Módulos principais do pipeline
│   ├── ingest.py          # Ingestão de dados da API
│   ├── transform.py       # Transformação e enriquecimento
│   └── load.py            # Persistência em banco de dados
├── tests/                  # Suíte completa de testes
│   ├── test_ingest.py     # Testes de ingestão da API
│   ├── test_transform.py  # Testes de transformação
│   ├── test_load.py       # Testes de carga no banco
│   └── test_pipeline.py   # Testes de integração com Great Expectations
├── expectations/           # Configurações de qualidade de dados
│   └── users_suite.py     # Suite de validações Great Expectations
├── grafana/               # Configurações de monitoramento
│   └── dashboard.json     # Dashboard de métricas
├── data/                  # Diretório para banco de dados
├── requirements.txt       # Dependências do projeto
├── pytest.ini           # Configuração do pytest
└── README.md             # Documentação do projeto
```

## ⚙️ Funcionalidades

### **1. Ingestão de Dados (`src/ingest.py`)**
- **Função**: `fetch_users()`
- **Responsabilidade**: Buscar dados da API JSONPlaceholder
- **Validações**: Status 200, estrutura correta, campos obrigatórios

### **2. Transformação de Dados (`src/transform.py`)**
- **Função**: `transform_users(users: list)`
- **Responsabilidade**: Aplicar regras de negócio e enriquecimento
- **Transformações**:
  - `emailDomain`: Extrai domínio do email (ex: "user@domain.com" → "domain.com")
  - `phoneDigits`: Mantém apenas dígitos do telefone (ex: "1-770-736-8031" → "17707368031")
  - `companyKey`: Converte nome da empresa para slug (ex: "Romaguera-Crona" → "romaguera-crona")

### **3. Persistência de Dados (`src/load.py`)**
- **Funções**: `load_to_db()`, `read_from_db()`
- **Responsabilidade**: Salvar/recuperar dados do SQLite
- **Features**: Serialização JSON para objetos complexos, gerenciamento de conexões

### **4. Validação de Qualidade (`expectations/users_suite.py`)**
- **Função**: `run_expectations(df)`
- **Responsabilidade**: Executar suite de validações Great Expectations
- **Features**: Geração automática de relatórios HTML (Data Docs)

## 🧪 Validações Implementadas

### **Testes de Ingestão (`test_ingest.py`)**
- ✅ API retorna status 200
- ✅ Lista com exatamente 10 usuários
- ✅ Campos obrigatórios presentes: `id`, `name`, `username`, `email`, `phone`
- ✅ Tipos corretos: `id` é inteiro
- ✅ Formato de email válido (contém @)

### **Testes de Transformação (`test_transform.py`)**
- ✅ Colunas transformadas existem: `emailDomain`, `phoneDigits`, `companyKey`
- ✅ `emailDomain` sem símbolo @
- ✅ `emailDomain` contém ponto (.)
- ✅ `phoneDigits` contém apenas dígitos
- ✅ `phoneDigits` com mínimo 7 caracteres
- ✅ `companyKey` em formato slug (lowercase, números, hifens)
- ✅ `companyKey` é único
- ✅ Sem valores nulos nos campos transformados

### **Testes de Carga (`test_load.py`)**
- ✅ Banco contém 10 registros
- ✅ Colunas transformadas presentes no banco
- ✅ Idempotência: executar 2x não duplica dados

### **Validações Great Expectations (`test_pipeline.py`)**
- ✅ Todos os campos obrigatórios existem
- ✅ Sem valores nulos em campos críticos
- ✅ Unicidade: `id`, `email`, `companyKey`
- ✅ Contagem exata de 10 linhas
- ✅ Formatos via regex para todos os campos

## 📦 Instalação e Execução

### **1. Instalação de Dependências**
```bash
pip install -r requirements.txt
```

### **2. Executar Todos os Testes**
```bash
pytest tests/ -v
```

### **3. Executar Testes Específicos**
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

### **4. Executar Pipeline Completo**
```python
from src.ingest import fetch_users
from src.transform import transform_users
from src.load import load_to_db
from expectations.users_suite import run_expectations

# Pipeline completo
users = fetch_users()
df_transformed = transform_users(users)
load_to_db(df_transformed)
results = run_expectations(df_transformed)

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
- ✅ **15 expectativas** Great Expectations
- ✅ **Validações de formato**, **tipos**, **unicidade**
- ✅ **Relatórios HTML** automáticos

### **Performance**
- ✅ **Execução em < 6 segundos**
- ✅ **Idempotente** (execuções múltiplas sem duplicação)
- ✅ **Gerenciamento eficiente** de conexões

## 🔧 Próximos Passos

1. **Monitoramento em tempo real** com Grafana
2. **Alertas automáticos** de falhas de validação
3. **Pipeline CI/CD** para execuções automáticas
4. **Escalabilidade** para múltiplas fontes de dados
5. **Versionamento** de schemas e expectativas

---

**Resultado**: Pipeline robusto, testado e documentado pronto para produção com garantia de qualidade de dados.
