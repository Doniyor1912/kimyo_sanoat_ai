import requests
import json
import sys

# 📂 1. Prompt faylini o‘qish
try:
    with open("prom.txt", "r", encoding="utf-8") as file:
        prompt_text = file.read()
except FileNotFoundError:
    print("❌ Xatolik: prompt.txt fayli topilmadi.")
    sys.exit(1)
except Exception as e:
    print(f"❌ Xatolik (prompt o‘qishda): {e}")
    sys.exit(1)

# 🧾 2. Payload ni tayyorlash
try:
    payload = json.dumps({
        "model": "llama3:70b",
        "prompt": prompt_text,
        "stream": False
    })
except Exception as e:
    print(f"❌ JSON tayyorlashda xatolik: {e}")
    sys.exit(1)

# 🌐 3. HTTP so‘rov yuborish
url = "http://192.168.7.179:11434/api/generate"
headers = {
    'Content-Type': 'application/json'
}

try:
    response = requests.post(url, headers=headers, data=payload, timeout=30)
    response.raise_for_status()  # HTTP 4xx/5xx bo‘lsa xatolik ko‘tariladi
except requests.exceptions.ConnectionError:
    print("❌ Ulanishda xatolik: Ollama server ishga tushmagan yoki IP noto‘g‘ri.")
    sys.exit(1)
except requests.exceptions.Timeout:
    print("❌ So‘rov muddati tugadi (timeout).")
    sys.exit(1)
except requests.exceptions.HTTPError as e:
    print(f"❌ HTTP xatolik: {e}")
    sys.exit(1)
except Exception as e:
    print(f"❌ Noma’lum xatolik (HTTP so‘rovda): {e}")
    sys.exit(1)

# 🧾 4. JSON parsing va natijani chiqarish
try:
    response_json = response.json()
    answer = response_json.get("response", "Javob yo‘q")
    print(answer)
except json.JSONDecodeError:
    print("❌ JSON formatda javobni o‘qib bo‘lmadi. Ehtimol, noto‘g‘ri javob qaytdi.")
except Exception as e:
    print(f"❌ Xatolik (javobni o‘qishda): {e}")

