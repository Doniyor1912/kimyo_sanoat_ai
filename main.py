import requests
import json
import sys

# 📂 1. Prompt faylini o‘qish
try:
    with open("prompt.txt", "r", encoding="utf-8") as file:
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
url = "http://192.168.240.175:11434/api/generate"
headers = {
    'Content-Type': 'application/json'
}


response = requests.post(url, headers=headers, data=payload, timeout=30)
response.raise_for_status()  # HTTP 4xx/5xx bo‘lsa xatolik ko‘tariladi


# 🧾 4. JSON parsing va natijani chiqarish

response_json = response.json()
answer = response_json.get("response", "Javob yo‘q")
print(answer)





















# import requests
# import json
#
# url = "http://192.168.5.129:11434/api/generate"
#
# payload = json.dumps({
#   "model": "llama3",
#   "message": "Shavkat Mirziyoyev",
#   "stream": False
# })
# headers = {
#   'Content-Type': 'application/json'
# }
#
# response = requests.request("POST", url, headers=headers, data=payload)
#
# print(response.text)

