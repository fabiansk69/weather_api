# 🌦 Weather API — Django + DRF

Proyecto que integra *Django REST Framework* con la API de *OpenWeatherMap* para consultar y almacenar registros de clima por ciudad.

---

## 📋 Requisitos previos

- Python 3.14.4
- Una API key de [OpenWeatherMap](https://openweathermap.org/api) (gratuita)

---

## 🚀 Instalación

### 1. Clonar el repositorio
```bash
git clone https://github.com/fabiansk69/weather_api.git
cd weather_api
2. Crear y activar el entorno virtual
bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
3. Instalar dependencias
bash
pip install -r requirements.txt
4. Configurar variables de entorno
Crea un archivo .env en la raíz del proyecto:

env
API_KEY=tu_api_key_aqui
DEBUG=True
SECRET_KEY=tu_secret_key_aqui
⚠️ Nunca subas el archivo .env a GitHub. Asegúrate de que está en tu .gitignore.

5. Aplicar migraciones
bash
python manage.py migrate
6. Iniciar el servidor
bash
python manage.py runserver
⚙️ Comando de gestión
El proyecto incluye un comando personalizado para consultar y guardar el clima de una ciudad directamente desde la terminal:

bash
python manage.py fetch_weather "Lima"
python manage.py fetch_weather "Bogotá"
🌐 Endpoints
POST /api/fetch-weather/
Consulta la API de OpenWeatherMap y guarda el registro en la base de datos.

Body:

json
{ "city": "Lima" }
Respuestas:

Código	Descripción
201 Created	Datos guardados correctamente
404 Not Found	Ciudad no encontrada
401 Unauthorized	API key inválida

GET /api/weather/
Lista todos los registros de clima almacenados. Soporta filtros opcionales por ciudad y fecha.

Ejemplo combinado:

Código
GET http://127.0.0.1:8000/api/weather/?city=Lima&timestamp=2026-04-10
Respuesta de ejemplo:

json
[
  {
    "id": 1,
    "city": "Lima",
    "temperature": 18.5,
    "humidity": 82.0,
    "timestamp": "2026-04-10T14:30:00Z"
  }
]
🔑 Panel de administración
Código
http://127.0.0.1:8000/admin/
Para crear un superusuario:

bash
python manage.py createsuperuser
🧪 Tests
Los tests cubren los dos endpoints principales usando mocks de la API externa.

🔑 Panel de administración (admin)
Login del admin:

Código
http://127.0.0.1:8000/admin/
Gestión de registros de clima (modelo WeatherRecord):

Código
http://127.0.0.1:8000/admin/weather/weatherrecord/
Aquí puedes ver, crear, editar y eliminar registros directamente desde la interfaz de Django Admin.

🌐 Endpoints de la app weather
1. Listar registros guardados
URL:

Código
http://127.0.0.1:8000/api/weather/
Método: GET

Función: Devuelve todos los registros almacenados en la base de datos.

2. Consultar clima en tiempo real (sin guardar)
URL:

Código
http://127.0.0.1:8000/api/fetch-weather/?city=Bogotá
Método: GET

Función: Consulta el clima actual de la ciudad indicada usando OpenWeatherMap.

3. Consultar y guardar clima en BD
URL:

Código
http://127.0.0.1:8000/api/fetch-weather/
Método: POST

Body JSON:

json
{ "city": "Bogotá" }

Ejecutar todos los tests
bash
python manage.py test
# o con pytest:
pytest
📂 Estructura del proyecto
Código
weather_api/
├── weather_api/          # Configuración principal de Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── weather/              # App principal
│   ├── management/
│   │   └── commands/
│   │       └── fetch_weather.py
│   ├── migrations/
│   ├── models.py         # Modelo WeatherRecord
│   ├── serializers.py    # ModelSerializer
│   ├── views.py          # APIView con GET/POST
│   ├── urls.py
│   └── tests.py
├── .env                  # Variables de entorno (no subir a git)
├── .gitignore
├── manage.py
└── requirements.txt
🛠 Tecnologías
Tecnología	Versión
Python	3.14.4
Django	6.0.4
Django REST Framework	3.x
Requests	2.x
python-dotenv	1.x
