import pytest


class TestCreateProduct:
    """Testes para criação de produtos"""
    
    def test_create_product_success(self, client):
        """Testa criação de produto com dados válidos"""
        response = client.post(
            "/api/v1/products",
            json={
                "name": "Notebook",
                "description": "Notebook de alta performance",
                "price": 3500.00,
                "quantity": 10,
                "active": True
            }
        )
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "Notebook"
        assert data["price"] == 3500.00
        assert data["quantity"] == 10
        assert "id" in data
        assert "created_at" in data

    def test_create_product_without_optional_fields(self, client):
        """Testa criação de produto com apenas campos obrigatórios"""
        response = client.post(
            "/api/v1/products",
            json={
                "name": "Mouse",
                "price": 50.00
            }
        )
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "Mouse"
        assert data["price"] == 50.00
        assert data["quantity"] == 0
        assert data["active"] is True

    def test_create_product_invalid_price(self, client):
        """Testa criação de produto com preço inválido"""
        response = client.post(
            "/api/v1/products",
            json={
                "name": "Produto",
                "price": -50.00
            }
        )
        assert response.status_code == 422

    def test_create_product_zero_price(self, client):
        """Testa criação de produto com preço zero"""
        response = client.post(
            "/api/v1/products",
            json={
                "name": "Produto",
                "price": 0
            }
        )
        assert response.status_code == 422

    def test_create_product_without_name(self, client):
        """Testa criação de produto sem nome"""
        response = client.post(
            "/api/v1/products",
            json={"price": 100.00}
        )
        assert response.status_code == 422

    def test_create_product_invalid_quantity(self, client):
        """Testa criação de produto com quantidade negativa"""
        response = client.post(
            "/api/v1/products",
            json={
                "name": "Produto",
                "price": 100.00,
                "quantity": -5
            }
        )
        assert response.status_code == 422


class TestReadProduct:
    """Testes para leitura de produtos"""
    
    def test_read_product_by_id_success(self, client):
        """Testa leitura de produto por ID"""
        # Criar um produto
        create_response = client.post(
            "/api/v1/products",
            json={
                "name": "Teclado",
                "price": 150.00,
                "quantity": 5
            }
        )
        product_id = create_response.json()["id"]
        
        # Ler o produto
        response = client.get(f"/api/v1/products/{product_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == product_id
        assert data["name"] == "Teclado"
        assert data["price"] == 150.00

    def test_read_product_not_found(self, client):
        """Testa leitura de produto que não existe"""
        response = client.get("/api/v1/products/9999")
        assert response.status_code == 404
        assert "não encontrado" in response.json()["detail"]

    def test_list_all_products(self, client):
        """Testa listagem de todos os produtos"""
        # Criar vários produtos
        for i in range(3):
            client.post(
                "/api/v1/products",
                json={
                    "name": f"Produto {i+1}",
                    "price": float(100 * (i+1))
                }
            )
        
        response = client.get("/api/v1/products")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 3

    def test_list_products_with_pagination(self, client):
        """Testa listagem de produtos com paginação"""
        # Criar 5 produtos
        for i in range(5):
            client.post(
                "/api/v1/products",
                json={
                    "name": f"Produto {i+1}",
                    "price": float(100 * (i+1))
                }
            )
        
        # Pegar primeiros 2
        response = client.get("/api/v1/products?skip=0&limit=2")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        
        # Pegar próximos 2
        response = client.get("/api/v1/products?skip=2&limit=2")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2

    def test_list_products_invalid_pagination(self, client):
        """Testa listagem com parâmetros de paginação inválidos"""
        response = client.get("/api/v1/products?skip=-1")
        assert response.status_code == 400
        
        response = client.get("/api/v1/products?limit=0")
        assert response.status_code == 400

    def test_list_active_products(self, client):
        """Testa listagem de apenas produtos ativos"""
        # Criar 2 produtos ativos e 1 inativo
        client.post(
            "/api/v1/products",
            json={"name": "Produto Ativo 1", "price": 100.00, "active": True}
        )
        client.post(
            "/api/v1/products",
            json={"name": "Produto Inativo", "price": 100.00, "active": False}
        )
        client.post(
            "/api/v1/products",
            json={"name": "Produto Ativo 2", "price": 100.00, "active": True}
        )
        
        response = client.get("/api/v1/products/active")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        for product in data:
            assert product["active"] is True


class TestUpdateProduct:
    """Testes para atualização de produtos"""
    
    def test_update_product_all_fields(self, client):
        """Testa atualização de todos os campos"""
        # Criar um produto
        create_response = client.post(
            "/api/v1/products",
            json={
                "name": "Produto Original",
                "description": "Descrição original",
                "price": 100.00,
                "quantity": 10,
                "active": True
            }
        )
        product_id = create_response.json()["id"]
        
        # Atualizar o produto
        response = client.put(
            f"/api/v1/products/{product_id}",
            json={
                "name": "Produto Atualizado",
                "description": "Descrição atualizada",
                "price": 150.00,
                "quantity": 20,
                "active": False
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Produto Atualizado"
        assert data["description"] == "Descrição atualizada"
        assert data["price"] == 150.00
        assert data["quantity"] == 20
        assert data["active"] is False

    def test_update_product_partial(self, client):
        """Testa atualização parcial (alguns campos)"""
        # Criar um produto
        create_response = client.post(
            "/api/v1/products",
            json={
                "name": "Produto",
                "price": 100.00,
                "quantity": 10
            }
        )
        product_id = create_response.json()["id"]
        
        # Atualizar apenas o preço
        response = client.put(
            f"/api/v1/products/{product_id}",
            json={"price": 200.00}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Produto"
        assert data["price"] == 200.00
        assert data["quantity"] == 10

    def test_update_product_not_found(self, client):
        """Testa atualização de produto que não existe"""
        response = client.put(
            "/api/v1/products/9999",
            json={"name": "Novo nome"}
        )
        assert response.status_code == 404

    def test_update_product_invalid_price(self, client):
        """Testa atualização com preço inválido"""
        # Criar um produto
        create_response = client.post(
            "/api/v1/products",
            json={"name": "Produto", "price": 100.00}
        )
        product_id = create_response.json()["id"]
        
        # Tentar atualizar com preço negativo
        response = client.put(
            f"/api/v1/products/{product_id}",
            json={"price": -50.00}
        )
        assert response.status_code == 422


class TestDeleteProduct:
    """Testes para exclusão de produtos"""
    
    def test_delete_product_success(self, client):
        """Testa exclusão bem-sucedida de produto"""
        # Criar um produto
        create_response = client.post(
            "/api/v1/products",
            json={"name": "Produto", "price": 100.00}
        )
        product_id = create_response.json()["id"]
        
        # Deletar o produto
        response = client.delete(f"/api/v1/products/{product_id}")
        assert response.status_code == 204
        
        # Verificar que não existe mais
        response = client.get(f"/api/v1/products/{product_id}")
        assert response.status_code == 404

    def test_delete_product_not_found(self, client):
        """Testa exclusão de produto que não existe"""
        response = client.delete("/api/v1/products/9999")
        assert response.status_code == 404

    def test_delete_multiple_products(self, client):
        """Testa exclusão de múltiplos produtos"""
        # Criar 3 produtos
        product_ids = []
        for i in range(3):
            response = client.post(
                "/api/v1/products",
                json={"name": f"Produto {i+1}", "price": float(100 * (i+1))}
            )
            product_ids.append(response.json()["id"])
        
        # Deletar todos
        for product_id in product_ids:
            response = client.delete(f"/api/v1/products/{product_id}")
            assert response.status_code == 204
        
        # Verificar lista vazia
        response = client.get("/api/v1/products")
        assert response.status_code == 200
        assert len(response.json()) == 0


class TestHealthCheck:
    """Testes para endpoints de saúde"""
    
    def test_health_check(self, client):
        """Testa endpoint de health check"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"

    def test_root_endpoint(self, client):
        """Testa endpoint raiz"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data

        data = response.json()
        assert data["id"] == user_id
        assert data["name"] == "John Doe"
        assert data["email"] == "john@example.com"

    def test_read_user_not_found(self, client):
        """Test reading a non-existent user"""
        response = client.get("/users/999")
        assert response.status_code == 404
        assert "User not found" in response.json()["detail"]

    def test_read_all_users(self, client):
        """Test reading all users"""
        client.post(
            "/users",
            json={"name": "John Doe", "email": "john@example.com"}
        )
        client.post(
            "/users",
            json={"name": "Jane Doe", "email": "jane@example.com"}
        )
        
        response = client.get("/users")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2


class TestUpdateUser:
    def test_update_user_success(self, client):
        """Test updating a user"""
        create_response = client.post(
            "/users",
            json={"name": "John Doe", "email": "john@example.com"}
        )
        user_id = create_response.json()["id"]
        
        response = client.put(
            f"/users/{user_id}",
            json={"name": "John Updated"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "John Updated"
        assert data["email"] == "john@example.com"

    def test_update_user_email(self, client):
        """Test updating user email"""
        create_response = client.post(
            "/users",
            json={"name": "John Doe", "email": "john@example.com"}
        )
        user_id = create_response.json()["id"]
        
        response = client.put(
            f"/users/{user_id}",
            json={"email": "newemail@example.com"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == "newemail@example.com"

    def test_update_user_not_found(self, client):
        """Test updating a non-existent user"""
        response = client.put(
            "/users/999",
            json={"name": "Updated"}
        )
        assert response.status_code == 404
        assert "User not found" in response.json()["detail"]


class TestDeleteUser:
    def test_delete_user_success(self, client):
        """Test deleting a user"""
        create_response = client.post(
            "/users",
            json={"name": "John Doe", "email": "john@example.com"}
        )
        user_id = create_response.json()["id"]
        
        response = client.delete(f"/users/{user_id}")
        assert response.status_code == 204
        
        # Verify user is deleted
        response = client.get(f"/users/{user_id}")
        assert response.status_code == 404

    def test_delete_user_not_found(self, client):
        """Test deleting a non-existent user"""
        response = client.delete("/users/999")
        assert response.status_code == 404
        assert "User not found" in response.json()["detail"]


class TestRoot:
    def test_read_root(self, client):
        """Test root endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        assert "Welcome" in response.json()["message"]
