import os
import requests
from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from dotenv import load_dotenv
from .models import WeatherRecord
from .serializers import WeatherRecordSerializer

# Cargar variables de entorno
load_dotenv()

# Vista GET para listar registros guardados en BD
class WeatherRecordList(generics.ListAPIView):
    queryset = WeatherRecord.objects.all()
    serializer_class = WeatherRecordSerializer

# Vista GET/POST para consultar clima
class FetchWeatherView(APIView):
    def get(self, request):
        city = request.query_params.get("city")
        api_key = os.getenv("API_KEY")

        if not api_key:
            return Response({"error": "API_KEY not found"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        if not city:
            return Response({"error": "City query parameter is required"}, status=status.HTTP_400_BAD_REQUEST)

        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)

        if response.status_code == 404:
            return Response({"error": f"City '{city}' not found"}, status=status.HTTP_404_NOT_FOUND)
        elif response.status_code == 401:
            return Response({"error": "Invalid API key"}, status=status.HTTP_401_UNAUTHORIZED)
        elif response.status_code != 200:
            return Response({"error": f"Error fetching data: {response.status_code}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        data = response.json()
        return Response({
            "city": city,
            "temperature": data['main']['temp'],
            "humidity": data['main']['humidity'],
            "source": "GET"
        }, status=status.HTTP_200_OK)

    def post(self, request):
        city = request.data.get("city")
        api_key = os.getenv("API_KEY")

        if not api_key:
            return Response({"error": "API_KEY not found"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        if not city:
            return Response({"error": "City is required"}, status=status.HTTP_400_BAD_REQUEST)

        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)

        if response.status_code == 404:
            return Response({"error": f"City '{city}' not found"}, status=status.HTTP_404_NOT_FOUND)
        elif response.status_code == 401:
            return Response({"error": "Invalid API key"}, status=status.HTTP_401_UNAUTHORIZED)
        elif response.status_code != 200:
            return Response({"error": f"Error fetching data: {response.status_code}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        data = response.json()
        temperature = data['main']['temp']
        humidity = data['main']['humidity']

        record = WeatherRecord.objects.create(
            city=city,
            temperature=temperature,
            humidity=humidity
        )

        serializer = WeatherRecordSerializer(record)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
