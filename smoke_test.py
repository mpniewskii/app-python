import urllib.request


with urllib.request.urlopen("http://127.0.0.1:5000/brak", timeout=2) as response:
    assert response.status == 200, f"Oczekiwano statusu 200, otrzymano {response.status}"

print("HTTP: OK")
