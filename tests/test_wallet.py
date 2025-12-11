import uuid
import pytest

@pytest.mark.asyncio
async def test_create_wallet_via_operation(client):
    response = await client.post("/api/v1/wallets/", json={})
    assert response.status_code == 200
    wallet_id = response.json()["wallet_id"]
    assert uuid.UUID(wallet_id)


@pytest.mark.asyncio
async def test_deposit(client):
    wallet = await client.post("/api/v1/wallets/", json={})
    wallet_id = wallet.json()["wallet_id"]

    response = await client.post(
        "/api/v1/wallets/operation",
        json={"wallet_id": wallet_id, "operation_type": "DEPOSIT", "amount": 100},
    )

    assert response.status_code == 200
    assert response.json()["balance"] == 100


@pytest.mark.asyncio
async def test_withdraw_success(client):
    wallet = await client.post("/api/v1/wallets/", json={})
    wallet_id = wallet.json()["wallet_id"]

    await client.post(
        "/api/v1/wallets/operation",
        json={"wallet_id": wallet_id, "operation_type": "DEPOSIT", "amount": 100},
    )

    response = await client.post(
        "/api/v1/wallets/operation",
        json={"wallet_id": wallet_id, "operation_type": "WITHDRAW", "amount": 70},
    )

    assert response.status_code == 200
    assert response.json()["balance"] == 30


@pytest.mark.asyncio
async def test_withdraw_insufficient_funds(client):
    wallet = await client.post("/api/v1/wallets/", json={})
    wallet_id = wallet.json()["wallet_id"]

    response = await client.post(
        "/api/v1/wallets/operation",
        json={"wallet_id": wallet_id, "operation_type": "WITHDRAW", "amount": 10},
    )

    assert response.status_code == 400


@pytest.mark.asyncio
async def test_get_balance(client):
    wallet = await client.post("/api/v1/wallets/", json={})
    wallet_id = wallet.json()["wallet_id"]

    await client.post(
        "/api/v1/wallets/operation",
        json={"wallet_id": wallet_id, "operation_type": "DEPOSIT", "amount": 59},
    )

    response = await client.get(f"/api/v1/wallets/{wallet_id}")
    assert response.status_code == 200
    assert response.json()["balance"] == 59


@pytest.mark.asyncio
async def test_get_nonexistent_wallet(client):
    unknown = str(uuid.uuid4())
    response = await client.get(f"/api/v1/wallets/{unknown}")
    assert response.status_code == 404
