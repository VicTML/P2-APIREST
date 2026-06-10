"""
Aplicação FastAPI principal
"""
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db, create_db_tables
from app.models import Product
from app.schemas import ProductCreate, ProductUpdate, ProductResponse
from app.crud import ProductCRUD

# Criar tabelas ao iniciar
create_db_tables()

# Criar aplicação FastAPI
app = FastAPI(
    title="API REST - Gerenciamento de Produtos",
    description="API completa para gerenciar produtos com operações CRUD",
    version="1.0.0"
)


@app.get("/", tags=["Root"])
def read_root():
    """Endpoint raiz da API"""
    return {
        "message": "Bem-vindo à API REST de Gerenciamento de Produtos",
        "docs": "/docs",
        "version": "1.0.0"
    }


@app.get("/health", tags=["Health"])
def health_check():
    """Verificação de saúde da API"""
    return {"status": "healthy"}


# ============================================================================
# CRUD de Produtos
# ============================================================================

@app.post(
    "/api/v1/products",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Products"],
    summary="Criar um novo produto"
)
def create_product(
    product_in: ProductCreate,
    db: Session = Depends(get_db)
):
    """
    Cria um novo produto no banco de dados.
    
    - **name**: Nome do produto (obrigatório)
    - **price**: Preço do produto (obrigatório, deve ser > 0)
    - **description**: Descrição do produto (opcional)
    - **quantity**: Quantidade em estoque (opcional, padrão 0)
    - **active**: Se o produto está ativo (opcional, padrão True)
    """
    return ProductCRUD.create(db=db, product_in=product_in)


@app.get(
    "/api/v1/products",
    response_model=list[ProductResponse],
    tags=["Products"],
    summary="Listar todos os produtos"
)
def list_products(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Retorna uma lista de todos os produtos com paginação.
    
    - **skip**: Número de registros a pular (padrão 0)
    - **limit**: Número máximo de registros (padrão 100)
    """
    if skip < 0 or limit < 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="skip deve ser >= 0 e limit deve ser >= 1"
        )
    return ProductCRUD.get_all(db=db, skip=skip, limit=limit)


@app.get(
    "/api/v1/products/active",
    response_model=list[ProductResponse],
    tags=["Products"],
    summary="Listar produtos ativos"
)
def list_active_products(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Retorna apenas os produtos ativos"""
    if skip < 0 or limit < 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="skip deve ser >= 0 e limit deve ser >= 1"
        )
    return ProductCRUD.get_active(db=db, skip=skip, limit=limit)


@app.get(
    "/api/v1/products/{product_id}",
    response_model=ProductResponse,
    tags=["Products"],
    summary="Obter detalhes de um produto"
)
def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    """
    Retorna os detalhes de um produto específico.
    
    - **product_id**: ID do produto a consultar
    """
    product = ProductCRUD.get_by_id(db=db, product_id=product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produto com ID {product_id} não encontrado"
        )
    return product


@app.put(
    "/api/v1/products/{product_id}",
    response_model=ProductResponse,
    tags=["Products"],
    summary="Atualizar um produto"
)
def update_product(
    product_id: int,
    product_in: ProductUpdate,
    db: Session = Depends(get_db)
):
    """
    Atualiza os dados de um produto existente.
    
    - **product_id**: ID do produto a atualizar
    - Qualquer campo pode ser atualizado (todos são opcionais)
    """
    product = ProductCRUD.update(db=db, product_id=product_id, product_in=product_in)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produto com ID {product_id} não encontrado"
        )
    return product


@app.delete(
    "/api/v1/products/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["Products"],
    summary="Deletar um produto"
)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    """
    Deleta um produto do banco de dados.
    
    - **product_id**: ID do produto a deletar
    """
    deleted = ProductCRUD.delete(db=db, product_id=product_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produto com ID {product_id} não encontrado"
        )


if __name__ == "__main__":
    import uvicorn
    from app.config import get_settings

    settings = get_settings()
    uvicorn.run(
        "app.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.debug
    )
