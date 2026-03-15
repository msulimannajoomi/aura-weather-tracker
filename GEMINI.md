# Gemini Playground - Aura Weather Tracker

Aura Weather is a professional, high-impact Django web application for global weather monitoring and interactive map tracking.

## Project Structure
- **Project Name:** `myproject`
- **Main App:** `hello_app`
- **Root Directory:** `/home/najoomi/gemini-playground`

## Core Features & Architecture
- **Immersive Dashboard:** A glassmorphic, single-screen UI accessible at the root (`/`).
- **Interactive Mapping:** Powered by **Leaflet.js** and **OpenStreetMap**, allowing users to click and pick locations worldwide.
- **Location Intelligence:** Integrated **Nominatim** for real-time address search and reverse geocoding.
- **Weather Data:** Powered by **Open-Meteo API** (Free, no key required).
- **Temporal Forecasts:** 
    - **Day Navigator:** Professional selection for "Yesterday", "Today", "Tomorrow", and more.
    - **24-Hour Timeline:** Hourly forecast showing temperature, weather conditions, and rain probability.

## Routes
- **Dashboard:** `/` - Main application interface.
- **Weather API:** `/api/weather/` - JSON endpoint fetching live forecast data based on `lat`, `lon`, and `date`.
- **Admin Panel:** `/admin/`

## Credentials
- **Admin Username:** `admin`
- **Admin Password:** `admin123`
- **Admin Email:** `admin@example.com`

## Development Commands
- **Start Server:** `python3 manage.py runserver 0.0.0.0:8000`
- **Apply Migrations:** `python3 manage.py migrate`
- **Create Superuser:** `python3 manage.py createsuperuser`

## Configuration Notes
- `hello_app` is registered in `INSTALLED_APPS` within `myproject/settings.py`.
- `myproject/urls.py` includes `hello_app.urls` at the root path (`''`).
- No external API keys are required for this project's current configuration.
