"""
Operações CRUD para Produto
"""
from sqlalchemy.orm import Session
from app.models import Product
from app.schemas import ProductCreate, ProductUpdate


class ProductCRUD:
    """Classe com operações CRUD para Produto"""

    @staticmethod
    def create(db: Session, product_in: ProductCreate) -> Product:
        """
        Cria um novo produto no banco de dados.
        
        Args:
            db: Sessão do banco de dados
            product_in: Dados do produto para criar
            
        Returns:
            Product: Produto criado
        """
        db_product = Product(**product_in.dict())
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def get_all(db: Session, skip: int = 0, limit: int = 100) -> list:
        """
        Obtém todos os produtos com paginação.
        
        Args:
            db: Sessão do banco de dados
            skip: Número de registros a pular
            limit: Número máximo de registros a retornar
            
        Returns:
            list: Lista de produtos
        """
        return db.query(Product).offset(skip).limit(limit).all()

    @staticmethod
    def get_by_id(db: Session, product_id: int) -> Product | None:
        """
        Obtém um produto por ID.
        
        Args:
            db: Sessão do banco de dados
            product_id: ID do produto
            
        Returns:
            Product | None: Produto ou None se não encontrado
        """
        return db.query(Product).filter(Product.id == product_id).first()

    @staticmethod
    def update(db: Session, product_id: int, product_in: ProductUpdate) -> Product | None:
        """
        Atualiza um produto no banco de dados.
        
        Args:
            db: Sessão do banco de dados
            product_id: ID do produto
            product_in: Dados a atualizar
            
        Returns:
            Product | None: Produto atualizado ou None se não encontrado
        """
        db_product = db.query(Product).filter(Product.id == product_id).first()
        if not db_product:
            return None

        update_data = product_in.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_product, field, value)

        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def delete(db: Session, product_id: int) -> bool:
        """
        Deleta um produto do banco de dados.
        
        Args:
            db: Sessão do banco de dados
            product_id: ID do produto
            
        Returns:
            bool: True se deletado, False se não encontrado
        """
        db_product = db.query(Product).filter(Product.id == product_id).first()
        if not db_product:
            return False

        db.delete(db_product)
        db.commit()
        return True

    @staticmethod
    def get_active(db: Session, skip: int = 0, limit: int = 100) -> list:
        """
        Obtém apenas os produtos ativos.
        
        Args:
            db: Sessão do banco de dados
            skip: Número de registros a pular
            limit: Número máximo de registros a retornar
            
        Returns:
            list: Lista de produtos ativos
        """
        return (
            db.query(Product)
            .filter(Product.active == True)
            .offset(skip)
            .limit(limit)
            .all()
        )
