from flask import Flask, request, jsonify, render_template_string
import api
import utils
import socket

app = Flask(__name__)

PAGE = """

<!DOCTYPE html>
<html>
<head>
  <title>Weather Trip Planner</title>
</head>
<body>
  <h1>Weather Trip Planner</h1>

  <form method="get">
    <input type="text" name="city" placeholder="City name" value="{{ city }}">
    <select name="view">
      <option value="all" {% if view == "all" %}selected{% endif %}>All days</option>
      <option value="rainy" {% if view == "rainy" %}selected{% endif %}>Rainy days only</option>
      <option value="dry" {% if view == "dry" %}selected{% endif %}>Dry days only</option>
      <option value="warmest" {% if view == "warmest" %}selected{% endif %}>Sort: warmest first</option>
      <option value="coldest" {% if view == "coldest" %}selected{% endif %}>Sort: coldest first</option>
      <option value="most_rain" {% if view == "most_rain" %}selected{% endif %}>Sort: most rain first</option>
      <option value="least_rain" {% if view == "least_rain" %}selected{% endif %}>Sort: least rain first</option>
    </select>
    <button type="submit">Show forecast</button>
  </form>

  {% if error %}
    <p style="color:red;">{{ error }}</p>
  {% endif %}

  {% if days %}
    <h2>Forecast for {{ name }}</h2>
    <table border="1" cellpadding="5">
      <tr>
        <th>Date</th>
        <th>Min</th>
        <th>Max</th>
        <th>Condition</th>
        <th>Rain chance</th>
      </tr>
      {% for day in days %}
      <tr>
        <td> {{ day.date }}</td>
        <td> {{ day.temp_min|round(1) }} &deg;C</td>
        <td> {{ day.temp_max|round(1) }} &deg;C</td>
        <td> {{ day.condition }}</td>
        <td> {{ day.rain_chance }} %</td>
      </tr>
      {% endfor %}
    </table>
  {% elif city and not error %}
    <p>No days match that filter.</p>
  {% endif %}

</body>
</html>

"""

@app.route("/")
def home():
    city = request.args.get("city").strip()
    view = request.args.get("view", "all")
    name = ""
    days = []
    error = ""

    if city != "":
        try:
            name, days = api.get_forecast(city)
            if view == "rainy":
                days = utils.filter_rain(days, True)
            elif view == "dry":
                days = utils.filter_rain(days, False)
            elif view == "warmest":
                days = utils.sort_by(days, "temp_max", True)
            elif view == "coldest":
                days = utils.sort_by(days, "temp_max", False)
            elif view == "most_rain":
                days = utils.sort_by(days, "rain_chance", True)
            elif view == "least_rain":
                days = utils.sort_by(days, "rain_chance", False)
        except api.WeatherError as e:
            error = str(e)

    return render_template_string(
        PAGE, hostname=socket.gethostname(), city=city, view=view,
        name=name, days=days, error=error,
    )                        


@app.route("/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)