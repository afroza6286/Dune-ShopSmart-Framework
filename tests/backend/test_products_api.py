import pytest

@pytest.mark.api
class TestProductsAPI:

    def test_list_products(self, api_client):
        response = api_client.get("/products")
        assert response.status_code == 200

        body = response.json()
        assert isinstance(body, dict)
        assert "products" in body
        assert isinstance(body["products"], list)

    def test_get_product_details(self, api_client, test_product_data):
        product_id = test_product_data["id"]

        response = api_client.get(f"/products/{product_id}")
        assert response.status_code == 200

        product = response.json()
        assert product["id"] == product_id

    @pytest.mark.parametrize("filter_input", ["electronics", "low-price", "featured"])
    def test_product_filtering(self, api_client, filter_input):
        response = api_client.get("/products", params={"filter": filter_input})

        assert response.status_code == 200
        body = response.json()

        assert "products" in body
