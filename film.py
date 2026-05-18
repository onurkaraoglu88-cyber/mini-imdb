import requests

api_key = "1236f0ee"

film_adi = input("Film adı gir: ")

url = f"http://www.omdbapi.com/?apikey={api_key}&t={film_adi}"

response = requests.get(url)
data = response.json()

if data["Response"] == "True":
    print("\n🎬 FİLM BİLGİLERİ")
    print("-" * 30)
    print("📌 Başlık:", data["Title"])
    print("📅 Yıl:", data["Year"])
    print("⭐ IMDB:", data["imdbRating"])
    print("🎭 Tür:", data["Genre"])
    print("🎬 Yönetmen:", data["Director"])
    print("👥 Oyuncular:", data["Actors"])
    print("📝 Konu:", data["Plot"])
    print("-" * 30)
else:
    print("Film bulunamadı!")
