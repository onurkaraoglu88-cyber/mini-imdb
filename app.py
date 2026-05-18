from flask import Flask, request
import requests

app = Flask(__name__)

API_KEY = "1236f0ee"

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Mini IMDb</title>

        <!-- PWA manifest bağlantısı -->
        <link rel="manifest" href="/static/manifest.json">

        <style>
            body {
                font-family: Arial;
                background: #0f172a;
                color: white;
                text-align: center;
                padding-top: 60px;
            }
            input {
                padding: 12px;
                width: 280px;
                border-radius: 8px;
                border: none;
            }
            button {
                padding: 12px 15px;
                border-radius: 8px;
                border: none;
                background: #38bdf8;
                cursor: pointer;
            }
        </style>
    </head>
    <body>
        <h1>🎬 Mini IMDb</h1>

        <form action="/film" method="get">
            <input name="name" placeholder="Film adı gir">
            <button type="submit">Ara</button>
        </form>

        <!-- Service Worker -->
        <script>
            if ("serviceWorker" in navigator) {
                navigator.serviceWorker.register("/sw.js");
            }
        </script>

    </body>
    </html>
    """

@app.route("/film")
def film():
    name = request.args.get("name")

    url = f"http://www.omdbapi.com/?apikey={API_KEY}&t={name}"
    response = requests.get(url)
    data = response.json()

    if data["Response"] == "True":
        return f"""
        <html>
        <head>
            <style>
                body {{
                    font-family: Arial;
                    background: #0f172a;
                    color: white;
                    text-align: center;
                    padding-top: 50px;
                }}
                .card {{
                    background: #1e293b;
                    padding: 20px;
                    margin: auto;
                    width: 400px;
                    border-radius: 12px;
                    box-shadow: 0px 0px 10px black;
                }}
                a {{
                    color: #38bdf8;
                    text-decoration: none;
                }}
            </style>
        </head>
        <body>
            <div class="card">
                <h1>{data['Title']}</h1>
                <p><b>📅 Yıl:</b> {data['Year']}</p>
                <p><b>⭐ IMDB:</b> {data['imdbRating']}</p>
                <p><b>🎭 Tür:</b> {data['Genre']}</p>
                <p><b>🎬 Yönetmen:</b> {data['Director']}</p>
                <p><b>👥 Oyuncular:</b> {data['Actors']}</p>
                <p><b>📝 Konu:</b> {data['Plot']}</p>
                <a href="/">← Geri dön</a>
            </div>
        </body>
        </html>
        """
    else:
        return "<h1>Film bulunamadı</h1><a href='/'>Geri</a>"

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
@app.route("/sw.js")
def sw():
    return app.send_static_file("sw.js")
