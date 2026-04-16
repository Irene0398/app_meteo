from app.exceptions import WeatherAppError
from app.services.weather_service import (
    format_current_weather,
    format_five_day_forecast,
    get_current_weather_by_city,
    get_five_day_forecast_by_city,
    get_multiple_cities_weather,
)


def show_menu() -> None:
    print("\n" + "═" * 40)
    print("🌤️  METEO SMART - Irene Edition")
    print("═" * 40)
    print("1️⃣  Meteo attuale di una città")
    print("2️⃣  Previsione a 5 giorni")
    print("3️⃣  Meteo per più città")
    print("4️⃣  Esci")
    print("═" * 40)


def handle_current_weather() -> None:
    city = input("\n🌍 Inserisci il nome di una città: ")

    try:
        weather = get_current_weather_by_city(city)
        print("\n📊 RISULTATO METEO\n")
        print(format_current_weather(weather))

    except WeatherAppError as exc:
        print(f"\n⚠️ Errore: {exc}")


def handle_forecast() -> None:
    city = input("\n🌍 Inserisci il nome di una città: ")

    try:
        forecast = get_five_day_forecast_by_city(city)
        print("\n📊 PREVISIONE A 5 GIORNI\n")
        print(format_five_day_forecast(forecast))

    except WeatherAppError as exc:
        print(f"\n⚠️ Errore: {exc}")


def handle_multiple_cities() -> None:
    cities = input("\n🌍 Inserisci più città separate da virgola: ")

    try:
        print("\n📊 RISULTATI MULTIPLI\n")
        print(get_multiple_cities_weather(cities))

    except WeatherAppError as exc:
        print(f"\n⚠️ Errore: {exc}")