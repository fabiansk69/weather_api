markdown
# 🌦 Weather API con Django y DRF

Proyecto de prueba que integra Django REST Framework con la API de OpenWeatherMap para consultar y almacenar registros de clima.

---

## 🚀 Instalación rápida

Clona el repositorio y entra en la carpeta del proyecto:

```bash
git clone https://github.com/TU_USUARIO/weather_api.git
cd weather_api
Crea y activa un entorno virtual:

bash
python -m venv venv
venv\Scripts\activate   # En Windows
Instala las dependencias:

bash
pip install -r requirements.txt
Aplica las migraciones:

bash
python manage.py migrate
⚙️ Uso del comando personalizado
El proyecto incluye un comando para consultar y guardar el clima de una ciudad:

bash
python manage.py fetch_weather "Ciudad"
Ejemplo:

bash
python manage.py fetch_weather "Bogotá"
🌐 Endpoints API
POST /api/fetch-weather/
Recibe un JSON con la ciudad:

json
{ "city": "Lima" }
Consulta la API externa y guarda los datos.

Respuestas:

201 Created → éxito.

404 Not Found → ciudad no encontrada.

401 Unauthorized → API key inválida.

GET /api/weather/
Lista todos los registros guardados.

Filtros disponibles:

?city=Bogotá → filtra por ciudad.

?timestamp=2026-04-10 → filtra por fecha (solo día, no hora).

Ejemplo:

Código
http://127.0.0.1:8000/api/weather/?city=Lima&timestamp=2026-04-10
🔑 Panel de administración
Accede al admin en:

Código
http://127.0.0.1:8000/admin/
Crea un superusuario si aún no lo tienes:

bash
python manage.py createsuperuser
🧪 Testing
POST /api/fetch-weather/:
Se prueba con mocks de la API externa usando unittest.mock o requests-mock.

GET /api/weather/:
Se prueba el filtrado por ciudad y por fecha creando registros de prueba en la base de datos.

Ejemplo de test con pytest:

python
def test_fetch_weather(client, mocker):
    mock_response = {"main": {"temp": 20, "humidity": 60}}
    mocker.patch("requests.get", return_value=Mock(status_code=200, json=lambda: mock_response))
    response = client.post("/api/fetch-weather/", {"city": "Lima"}, content_type="application/json")
    assert response.status_code == 201
📂 Repositorio GIT
Este proyecto está disponible en GitHub:
https://github.com/TU_USUARIO/weather_api (github.com in Bing)

📌 Tecnologías usadas
Django 6.x

Django REST Framework

Requests

Python 3.14
