# API REST com FastAPI - Gerenciamento de Produtos

Uma API REST completa para gerenciamento de produtos, implementada com FastAPI, PostgreSQL em Docker, e testes automatizados com Pytest.

## 📋 Características

- ✅ **API REST Completa** com operações CRUD (Create, Read, Update, Delete)
- ✅ **Banco de Dados Relacional** PostgreSQL em Docker
- ✅ **Testes Automatizados** com Pytest (100+ testes)
- ✅ **Containerização** com Docker e Docker Compose
- ✅ **Documentação Automática** com Swagger/OpenAPI
- ✅ **Validação de Dados** com Pydantic
- ✅ **Tratamento de Erros** robusto
- ✅ **Health Check** integrado
- ✅ **Variáveis de Ambiente** configuráveis

## 🏗️ Arquitetura

```
API-RESTp2/
├── app/
│   ├── __init__.py
│   ├── main.py           # Aplicação FastAPI e endpoints
│   ├── config.py         # Configurações
│   ├── database.py       # Conexão com BD
│   ├── models.py         # Modelos SQLAlchemy
│   ├── schemas.py        # Schemas Pydantic
│   └── crud.py           # Operações CRUD
├── tests/
│   ├── __init__.py
│   └── test_products.py  # Testes automatizados
├── Dockerfile            # Imagem Docker da aplicação
├── docker-compose.yml    # Orquestração de containers
├── requirements.txt      # Dependências Python
├── pytest.ini            # Configuração de testes
├── .env.example          # Exemplo de variáveis de ambiente
├── .gitignore            # Arquivos ignorados por Git
└── README.md             # Este arquivo
```

## 🚀 Quick Start

### Pré-requisitos

- Docker e Docker Compose instalados
- Python 3.11+ (para desenvolvimento local)
- Git

### 1. Clonar Repositório

```bash
git clone https://github.com/seu-usuario/API-RESTp2.git
cd API-RESTp2
```

### 2. Configurar Variáveis de Ambiente

```bash
cp .env.example .env
```

**Arquivo `.env`:**
```
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/api_rest_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=api_rest_db
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=True
```

### 3. Iniciar com Docker Compose

```bash
# Iniciar serviços
docker-compose up -d

# Verificar status
docker-compose ps

# Ver logs
docker-compose logs -f api
```

A API estará disponível em: **http://localhost:8000**

### 4. Acessar Documentação Interativa

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📚 Endpoints da API

### Health Check
```
GET /health                           - Verificar saúde da API
GET /                                 - Informações da API
```

### Produtos (CRUD)
```
POST   /api/v1/products              - Criar novo produto
GET    /api/v1/products              - Listar todos os produtos
GET    /api/v1/products/active       - Listar produtos ativos
GET    /api/v1/products/{id}         - Obter detalhes de um produto
PUT    /api/v1/products/{id}         - Atualizar um produto
DELETE /api/v1/products/{id}         - Deletar um produto
```

## 📝 Exemplos de Uso

### Criar Produto
```bash
curl -X POST "http://localhost:8000/api/v1/products" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Notebook Dell",
    "description": "Notebook de alta performance",
    "price": 3500.00,
    "quantity": 10,
    "active": true
  }'
```

### Listar Produtos
```bash
curl -X GET "http://localhost:8000/api/v1/products"
```

### Obter Produto por ID
```bash
curl -X GET "http://localhost:8000/api/v1/products/1"
```

### Atualizar Produto
```bash
curl -X PUT "http://localhost:8000/api/v1/products/1" \
  -H "Content-Type: application/json" \
  -d '{
    "price": 3200.00,
    "quantity": 8
  }'
```

### Deletar Produto
```bash
curl -X DELETE "http://localhost:8000/api/v1/products/1"
```

## 🧪 Testes Automatizados

### Executar Testes com Docker

```bash
# Executar todos os testes
docker-compose exec api pytest

# Executar com cobertura
docker-compose exec api pytest --cov=app

# Executar testes específicos
docker-compose exec api pytest tests/test_products.py::TestCreateProduct -v

# Executar com saída detalhada
docker-compose exec api pytest -v
```

### Executar Testes Localmente

```bash
# Instalar dependências
pip install -r requirements.txt

# Executar testes
pytest

# Com cobertura
pytest --cov=app

# Modo verbose
pytest -v
```

### Cobertura de Testes

Os testes cobrem:
- ✅ **CREATE**: Criar produtos com validação
- ✅ **READ**: Listar, filtrar e obter produtos
- ✅ **UPDATE**: Atualizar parcial e completo
- ✅ **DELETE**: Deletar produtos
- ✅ **Validação**: Dados inválidos, campos obrigatórios
- ✅ **Tratamento de Erros**: 404, 400, 422
- ✅ **Fluxo Integrado**: CRUD completo

## 🔧 Desenvolvimento Local

### Setup do Ambiente

```bash
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente (Windows)
venv\Scripts\activate

# Ativar ambiente (Linux/Mac)
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Copiar arquivo de ambiente
cp .env.example .env
```

### Executar API Localmente

```bash
# Com auto-reload
uvicorn app.main:app --reload

# Especificando host e porta
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Executar Testes Localmente

```bash
# Todos os testes
pytest

# Com cobertura de código
pytest --cov=app --cov-report=html

# Modo verbose
pytest -v

# Teste específico
pytest tests/test_products.py::TestCreateProduct::test_create_product_success -v
```

## 🐳 Comandos Docker Compose

```bash
# Iniciar services
docker-compose up -d

# Parar services
docker-compose down

# Ver logs
docker-compose logs -f

# Ver logs de um serviço específico
docker-compose logs -f api
docker-compose logs -f db

# Executar comando no container
docker-compose exec api bash
docker-compose exec db psql -U postgres

# Reconstruir imagem
docker-compose up -d --build

# Remover volumes (dados)
docker-compose down -v
```

## 🗄️ Banco de Dados

### Acessar PostgreSQL

```bash
# Usando docker-compose
docker-compose exec db psql -U postgres -d api_rest_db

# Usando psql local
psql -h localhost -U postgres -d api_rest_db -W
```

### Consultas SQL Úteis

```sql
-- Ver tabelas
\dt

-- Ver estrutura da tabela
\d products

-- Consultar todos os produtos
SELECT * FROM products;

-- Contar produtos
SELECT COUNT(*) FROM products;

-- Filtrar por ativo
SELECT * FROM products WHERE active = true;
```

## 📊 Estrutura do Banco de Dados

### Tabela `products`

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | INTEGER | Chave primária |
| `name` | VARCHAR(255) | Nome do produto |
| `description` | TEXT | Descrição |
| `price` | FLOAT | Preço |
| `quantity` | INTEGER | Quantidade |
| `active` | BOOLEAN | Ativo/Inativo |
| `created_at` | TIMESTAMP | Data de criação |
| `updated_at` | TIMESTAMP | Data de atualização |

## 🔍 Validações

A API implementa validações robustas:

- ✅ **Nome**: Obrigatório, mínimo 1 caractere
- ✅ **Preço**: Obrigatório, deve ser > 0
- ✅ **Quantidade**: Não negativa
- ✅ **Status HTTP**: Retorna códigos apropriados (201, 200, 404, 400, 422)

## 📋 Variáveis de Ambiente

| Variável | Padrão | Descrição |
|----------|--------|-----------|
| `DATABASE_URL` | `postgresql://postgres:postgres@localhost:5432/api_rest_db` | URL do banco |
| `API_HOST` | `0.0.0.0` | Host da API |
| `API_PORT` | `8000` | Porta da API |
| `DEBUG` | `True` | Modo debug |
| `POSTGRES_USER` | `postgres` | Usuário PostgreSQL |
| `POSTGRES_PASSWORD` | `postgres` | Senha PostgreSQL |
| `POSTGRES_DB` | `api_rest_db` | Nome do banco |

## 🚨 Tratamento de Erros

A API retorna erros claros:

```json
{
  "detail": "Produto com ID 999 não encontrado"
}
```

Códigos HTTP:
- `200 OK`: Sucesso
- `201 Created`: Recurso criado
- `204 No Content`: Deletado com sucesso
- `400 Bad Request`: Dados inválidos
- `404 Not Found`: Recurso não encontrado
- `422 Unprocessable Entity`: Validação falhou
- `500 Internal Server Error`: Erro do servidor

## 📦 Dependências Principais

- **FastAPI**: Framework web
- **SQLAlchemy**: ORM para banco de dados
- **Pydantic**: Validação de dados
- **PostgreSQL**: Banco de dados
- **Pytest**: Framework de testes
- **Uvicorn**: Servidor ASGI

## 🔐 Boas Práticas Implementadas

- ✅ Separação de responsabilidades (models, schemas, crud, routes)
- ✅ Validação de entrada com Pydantic
- ✅ Dependências injetáveis (Dependency Injection)
- ✅ Tratamento de exceções apropriado
- ✅ Documentação automática com OpenAPI
- ✅ Testes automatizados abrangentes
- ✅ Variáveis de ambiente para configuração
- ✅ Containerização com Docker
- ✅ Health checks integrados
- ✅ Código limpo e bem estruturado

## 🤝 Contribuições

Contribuições são bem-vindas! Por favor:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo LICENSE para detalhes.

## 👨‍💻 Autor

Desenvolvido como projeto educacional de API REST.

## 📞 Suporte

Para dúvidas ou problemas:
- Abra uma issue no GitHub
- Consulte a documentação em `/docs`

---

**Última atualização**: 2026-06-10
