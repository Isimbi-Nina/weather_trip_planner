# Weather Trip Planner

A beginner-friendly Python app that helps you check the weather and plan outings or trips. It comes in two forms:

- a **command-line app** (`main.py`) with a menu, colourful tables and friendly error messages;
- a **tiny Flask web app** (`app.py`) that reuses the same API code, shows the forecast in an HTML table, and is deployed on a web server (Web01) with Docker.

All weather data comes from the [OpenWeatherMap API](https://openweathermap.org/api) (Geocoding, Current Weather and 5-day / 3-hour Forecast), in metric units.

## Features

- Current weather for any city (temperature, feels like, condition, humidity, wind).
- 5-day forecast, one row per day: date, min/max temperature, condition, rain chance.
- Filter forecast days: rainy / dry, or by temperature range.
- Compare 2-5 cities and sort by warmest, coldest, most rain or least rain.
- **Trip advice:** picks the best day for an outing (little rain, comfortable temperature), the day to avoid, and a short packing list (umbrella, warm jacket, sunscreen...), so the forecast becomes a decision.
- Friendly handling of: no internet, timeouts, invalid/missing API key (401), city not found (404), rate limit (429), API down or empty/invalid response (5xx), and invalid menu input. No stack traces.
- Flask page with a sort/filter dropdown, the server hostname, and a `/health` endpoint on port 8080.
- API responses are cached for 10 minutes (faster, and fewer API calls).
- city names are validated (letters, spaces and `- . ' ,` only, max 50 characters), and the web page escapes all text so it is safe from XSS.
-a `Dockerfile` - the web app is deployed in a Docker container.

## Project structure

| File | Purpose |
| --- | --- |
| `main.py` | CLI menu and user input |
| `api.py` | All OpenWeatherMap calls and error handling |
| `display.py` | `rich` tables and colours |
| `utils.py` | Filter and sort functions |
| `app.py` | Flask web app (port 8080) |
| `Dockerfile` | Builds the container used to deploy the web app |
| `requirements.txt` | Python dependencies |


## How to get an OpenWeatherMap API key

1. Create a free account at <https://home.openweathermap.org/users/sign_up>.
2. Open **My API keys** (<https://home.openweathermap.org/api_keys>) and copy the default key (or generate a new one).
3. A new key can take **up to a couple of hours** to activate. Until then you will see the "Invalid API key (401)" message.
4. The free plan is enough: this app uses the Geocoding, Current Weather and 5-day / 3-hour Forecast APIs.

## How to run locally

```bash
# 1. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux / macOS

# 2. Install the dependencies
pip install -r requirements.txt

# 3. Add your API key
create .env         # Windows   (Linux/macOS: cp .env.example .env)
# Now open .env and set OPENWEATHER_API_KEY=your real key

# 4a. Run the command-line app
python main.py

# 4b. ...or run the web app
python app.py
```

The `.env` file is listed in `.gitignore`, so your key is never committed.

### Using the CLI

Type a number from the menu:

1. **Current weather** - enter a city, e.g. `Kigali`.
2. **5-day forecast** - enter a city.
3. **Filter forecast days** - enter a city, then choose rainy days, dry days, or a temperature range (a day matches when its daily high is inside the range). A day counts as "rainy" when its rain chance is 50% or more.
4. **Compare cities** - enter 2-5 cities separated by commas (e.g. `Kigali, Musanze, Rubavu`) and choose how to sort them (warmest, coldest, most rain, least rain). The table shows each city's average daily high and average rain chance over the forecast.
5. **Trip advice** - enter a city and get the best day to go out, the day to avoid, and what to pack. Days are ranked by rain chance plus the distance of the daily high from a comfortable 22 °C. The packing list depends on the forecast: an umbrella if any day has a rain chance of 50% or more, a warm jacket if it drops below 12 °C, sunscreen and water if it goes above 28 °C.
6. **Exit**

If you misspell a city you get a "city not found" message and can try again.

## How I deployed to Web01

The web app runs in a Docker container on Web01, so the server only needs Docker and Git (no Python setup). The `Dockerfile` installs the packages from `requirements.txt` and starts the app with gunicorn on port 8080.

1. **Push the code to GitHub** from my computer. `.env` is in `.gitignore`, so the API key is not uploaded.
   ```bash
   git add .
   git commit -m "Add Dockerfile"
   git push
   ```

2. **Connect to Web01 over SSH.**
   ```bash
   ssh ubuntu@ip_of_web01
   ```

3. **Install Docker and Git** (Ubuntu).
   ```bash
   sudo apt update
   sudo apt install -y docker.io git
   ```

4. **Clone the repository** into my home folder.
   ```bash
   cd ~
   git clone https://github.com/Isimbi-Nina/weather_trip_planner.git
   cd weather-trip-planner
   ```

5. **Create the `.env` file** with my API key on the server.
   ```bash
   nano .env        # set OPENWEATHER_API_KEY=your real key
   ```

6. **Build the Docker image.**
   ```bash
   sudo docker build -t weather-trip-planner .
   ```

7. **Run the container.**
   ```bash
   sudo docker run -d --name weather --restart always -p 3000:3000 --env-file .env weather-trip-planner
   ```
   - `-d` runs it in the background.
   - `--restart always` starts it again after a crash or a server reboot.
   - `-p 3000:3000` connects port 8080 on the server to port 3000 in the container.
   - `--env-file .env` gives the container the API key (the `.env` file is not copied into the image).

8. **Open the port** if a firewall is active.
   ```bash
   sudo ufw allow 3000/tcp
   ```

The app is now available at `http://WEB01_IP:3000`.

### Updating the app after a code change

```bash
cd ~/weather-trip-planner
git pull
sudo docker build -t weather-trip-planner .
sudo docker rm -f weather
sudo docker run -d --name weather --restart always -p 3000:3000 --env-file .env weather-trip-planner
```

### Useful Docker commands

- `sudo docker ps` - check that the container is running
- `sudo docker logs weather` - see the app's output and errors
- `sudo docker restart weather` - restart the app
- `sudo docker stop weather` - stop the app

## How to test it

1. On Web01, check the container is running: `sudo docker ps` should show `weather` with the status `Up`.
2. Check the health endpoint: `curl http://localhost:3000/health` should return `{"hostname": "...", "status": "ok"}`.
3. From my own computer, open `http://WEB01_IP:3000` in a browser (replace `WEB01_IP` with the server's address).
4. Type a city (e.g. `Kigali`) and click **Show forecast**. Try the dropdown to filter rainy/dry days or sort the table.
5. Type a misspelled city (e.g. `Xyzqwrt`) and check that you get a "City not found" message.
6. Restart test: `sudo docker restart weather`, then reload the page to check the app comes back.
## Challenges and how I solved them

- **The forecast has 3-hour slots, not days.** I group the slots by date and calculate min/max temperature, the most common condition, and the highest rain chance for each day.
- **Dates.** I group the slots using the date in each slot's `dt_txt` text (UTC). For cities far from UTC a "day" can be shifted by a few hours, which is fine for a simple planner.
- **Misspelled cities.** The Geocoding API returns an empty list for unknown names. I turn that into a clear "city not found" message instead of a crash.
- **Many kinds of failures.** All of them are caught in one place (`api.py`) and converted into one `WeatherError` with a friendly message, so `main.py` and `app.py` stay simple.
- **Too many API calls.** The free plan has a rate limit, so I added a simple dictionary cache that keeps each answer for 10 minutes.
- **Safe input.** City names are checked before they are sent to the API, and Flask escapes text in the HTML page.
- **Keeping the API key secret.** The key is read from `.env` with `python-dotenv`, and `.env` is in `.gitignore`. Only `.env.example` is shared.
- **Deploying the same way everywhere.** Docker packs Python, the packages and the app into one image, so it runs on Web01 the same way as on my computer. The API key stays out of the image and is passed in with `--env-file`.
- **Sharing code between the CLI and the web app.** Network code lives only in `api.py` and sorting/filtering only in `utils.py`, so both apps reuse them.

## Credits

- Weather data: [OpenWeatherMap API](https://openweathermap.org/api)
- [requests](https://requests.readthedocs.io/) - HTTP calls
- [python-dotenv](https://github.com/theskumar/python-dotenv) - reads the `.env` file
- [rich](https://github.com/Textualize/rich) - tables and colours in the terminal
- [Flask](https://flask.palletsprojects.com/) - the web app
- [gunicorn](https://gunicorn.org/) - production web server
- [Docker](https://www.docker.com/) - containers 

## Demo Video

https://www.loom.com/share/5c8f0ed4267444b481593ad524a23536