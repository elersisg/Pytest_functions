import pytest, requests

# Main endpoint
BASE_URL = "https://jsonplaceholder.typicode.com"

def test_obtain_user_data():
    "Verificar que el endpoint GET devuelv usuario y codigo valido (200)"
    
    # Pedir get al servicio
    response = requests.get(f"{BASE_URL}/users/1")
    
    #Asertion: servidor responde correctamemnte
    assert response.status_code == 200, f"Error: El response correcto es 200, pero dio {response.status_code}"
    
    #Parsear respuesta
    data = response.json()
        
    #Validar estructura correcta del JSON con assert
    assert data["id"] == 1
    assert "name" in data, "el JSon no posee el campo 'name'"
    assert data ["email"] != "", "El email del usuario viene vacio"
    