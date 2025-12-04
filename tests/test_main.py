import copy
import pytest
from fastapi.testclient import TestClient
from typing import Any
from app.main import app, balances

client = TestClient(app)


_initial_balances = copy.deepcopy(balances)#Сохраняем баланс


@pytest.fixture(autouse=True)
def reset_balances():
    """ Перед каждым тестом откатываем баланс"""
    balances.clear()
    balances.extend(copy.deepcopy(_initial_balances))


def test_ping():
    response = client.get("/ping")
    assert response.status_code == 200
    assert response.json() == {"message": "ping"}


def test_get_balance_existing():
    response = client.get("/balance/1")
    assert response.status_code == 200
    data = response.json()
    assert data["Баланс"] == 1000
    assert data["Имя"] == "Влад"


def test_get_balance_not_found():
    response = client.get("/balance/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Счет не найден"


def test_create_balance():
    payload:dict[str,Any] = {"balance": 5000, "name": "Новый"}
    response = client.post("/balance", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"

    response_all = client.get("/balances")
    all_balances = response_all.json()
    assert len(all_balances) == 3
    assert all_balances[-1]["name"] == "Новый"
    assert all_balances[-1]["balance"] == 5000


def test_update_balance():
    payload:dict[str,Any] = {"balance": 777, "name": "Обновлённый"}
    response = client.put("/balance/1", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "update"
    assert data["data"]["id"] == 1
    assert data["data"]["balance"] == 777
    assert data["data"]["name"] == "Обновлённый"


def test_update_balance_not_found():
    payload:dict[str,Any] = {"balance": 777, "name": "Кто-то"}
    response = client.put("/balance/999", json=payload)
    assert response.status_code == 404
    assert response.json()["detail"] == "Счет не найден"


def test_delete_balance():
    response = client.delete("/balance/1")
    assert response.status_code == 200
    assert response.json()["status"] == "Выполненно"

    response_all = client.get("/balances")
    all_balances = response_all.json()
    ids = [b["id"] for b in all_balances]
    assert 1 not in ids


def test_delete_balance_not_found():
    response = client.delete("/balance/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Счет не найден"
