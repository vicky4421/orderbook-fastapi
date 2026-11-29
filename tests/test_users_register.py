import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app


@pytest.mark.asyncio
async def test_successful_user_registration():
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as ac:
        response = await ac.post(
            "/api/v1/users/register",
            json={
                "username": "john_doe",
                "name": "John Doe",
                "shop_name": "John's Shop",
                "password": "securepassword123",
                "email": "john@example.com",
                "contact_number": "1234567890",
                "role": "owner",
            },
        )
    assert response.status_code == 201
    data = response.json()
    assert data["success"] is True
    user = data["data"]
    assert user["username"] == "john_doe"
    assert user["name"] == "John Doe"
    assert user["shop_name"] == "John's Shop"
    assert user["email"] == "john@example.com"
    assert user["contact_number"] == "1234567890"
    assert user["role"] == "owner"
    assert "password_hash" not in user
    assert "password" not in user


@pytest.mark.asyncio
async def test_duplicate_username_conflict():
    payload = {
        "username": "duplicate_user",
        "name": "Test User",
        "shop_name": "Test Shop",
        "password": "securepassword123",
    }
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as ac:
        # First registration
        resp1 = await ac.post("/api/v1/users/register", json=payload)
        assert resp1.status_code == 201

        # Second registration with same username
        resp2 = await ac.post("/api/v1/users/register", json=payload)
        assert resp2.status_code == 409
        error_data = resp2.json()
        assert error_data["success"] is False
        assert "message" in error_data


@pytest.mark.asyncio
async def test_validation_errors():
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as ac:
        # Password too short (< 8 chars)
        response = await ac.post(
            "/api/v1/users/register",
            json={
                "username": "short_pwd",
                "name": "Test",
                "shop_name": "Shop",
                "password": "short",
            },
        )
        assert response.status_code == 422

        # Missing required fields (e.g. shop_name)
        response2 = await ac.post(
            "/api/v1/users/register",
            json={
                "username": "missing_shop",
                "name": "Test",
                "password": "securepassword123",
            },
        )
        assert response2.status_code == 422


@pytest.mark.asyncio
async def test_input_normalization():
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as ac:
        response = await ac.post(
            "/api/v1/users/register",
            json={
                "username": "  UPPER_USER  ",
                "name": "  Alice Smith  ",
                "shop_name": "  Alice's Boutique  ",
                "password": "securepassword123",
            },
        )
    assert response.status_code == 201
    user = response.json()["data"]
    assert user["username"] == "upper_user"
    assert user["name"] == "Alice Smith"
    assert user["shop_name"] == "Alice's Boutique"
