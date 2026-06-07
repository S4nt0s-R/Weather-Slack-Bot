# API
Weather data is obtained using the OpenWeatherMap API for Weather and Energy Data: https://openweathermap.org/api/.

## Endpoints Used

### Current Weather Endpoint
**API call:**
```
https://api.openweathermap.org/data/2.5/weather?q={city name}&appid={API key}&units=metric
```

**Parameters:**
- `q` (required): City name
- `appid` (required): Your unique API key
- `units=metric` (recommended): Returns temperature in Celsius

**Data Used:**
- `main.temp`: Current temperature
- `main.feels_like`: Perceived temperature

---

### 5-Day Forecast Endpoint
**API call:**
```
https://api.openweathermap.org/data/2.5/forecast?q={city name}&appid={API key}&units=metric
```

**Parameters:**
- `q` (required): City name
- `appid` (required): Your unique API key
- `units=metric` (recommended): Returns temperature in Celsius

**Data Used:**
- `list[].dt_txt`: Forecast timestamp (date and time)
- `list[].main.temp`: Forecasted temperature
- `list[].main.feels_like`: Perceived temperature for forecast

**Filtering:**
- The bot retrieves one forecast entry per day (the latest available)
- Today's forecasts are excluded (only shows future days)
- Maximum 5 days of forecast data are displayed

---

## Response Format
Both endpoints return JSON with weather data. The bot processes this data and displays only temperature and "feels like" values in a user-friendly Slack format.

## References
- https://openweathermap.org/api/current
- https://openweathermap.org/api/forecast5
- https://openweathermap.org/current