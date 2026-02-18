# ☁️ Global Weather Explorer

A fast and efficient weather lookup application that provides instant atmospheric data for any city around the globe using the OpenWeatherMap API.

## 🚀 Features

- **🌍 City-wise Search**: Get weather updates for any city by just entering its name.
- **🌡️ Detailed Metrics**: View temperature (in Celsius), pressure, and humidity levels.
- **📍 Location Context**: Displays country codes and exact geographical coordinates.
- **⚡ Fast Response**: Optimized API calls for a snappy user experience.
- **⚠️ Error Handling**: Clear feedback if a city is not found or if there are API issues.

## 🛠️ Tech Stack

- **Backend**: Python, [Django](https://www.djangoproject.com/)
- **Frontend**: HTML5, CSS3, JavaScript
- **API**: [OpenWeatherMap API](https://openweathermap.org/api)
- **Networking**: `requests` library

## ⚙️ Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd "Weather App Using Django"
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install django requests python-dotenv
   ```

4. **API Key Setup**:
   Create a `.env` file in the `weather` directory:
   ```env
   WEATHER_API_KEY=your_openweathermap_api_key
   SECRET_KEY=your_django_secret_key
   DEBUG=True
   ```

5. **Run Migrations**:
   ```bash
   cd weather
   python manage.py migrate
   ```

6. **Start the server**:
   ```bash
   python manage.py runserver
   ```

## 📝 Usage

1. Launch the app and go to the homepage.
2. Type the name of a city (e.g., "London", "Tokyo", "New York") into the search bar.
3. Hit "Submit" to see the current country, coordinates, and weather conditions.

## 📄 License

This project is licensed under the MIT License.
