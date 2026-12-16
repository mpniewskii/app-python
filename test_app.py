from app import app


def test_home():
    client = app.test_client()
    response = client.get('/')
    assert response.status_code == 200, f"Oczekiwano statusu 200, otrzymano {response.status_code}"
    assert response.get_data(as_text=True).strip(), "Odpowiedź jest pusta"
    print("Test aplikacji: OK")


if __name__ == '__main__':
    test_home()
