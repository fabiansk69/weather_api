import requests
import os
from django.core.management.base import BaseCommand, CommandError
from weather.models import WeatherRecord
from dotenv import load_dotenv

# Cargar variables desde el archivo .env
load_dotenv()

class Command(BaseCommand):
    help = 'Fetch weather data for a given city using OpenWeatherMap API'

    def add_arguments(self, parser):
        parser.add_argument('city', type=str, help='City name to fetch weather data')

    def handle(self, *args, **kwargs):
        city = kwargs['city']
        api_key = os.getenv('API_KEY')

        if not api_key:
            raise CommandError("API_KEY not found in .env file")

        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        response = requests.get(url)

        if response.status_code == 404:
            self.stdout.write(self.style.ERROR(f"City '{city}' not found"))
            return
        elif response.status_code == 401:
            self.stdout.write(self.style.ERROR("Invalid API key"))
            return
        elif response.status_code != 200:
            self.stdout.write(self.style.ERROR(f"Error fetching data: {response.status_code}"))
            return

        data = response.json()
        temperature = data['main']['temp']
        humidity = data['main']['humidity']

        WeatherRecord.objects.create(
            city=city,
            temperature=temperature,
            humidity=humidity
        )

        self.stdout.write(self.style.SUCCESS(
            f"Weather data saved for {city}: {temperature}°C, {humidity}% humidity"
        ))

