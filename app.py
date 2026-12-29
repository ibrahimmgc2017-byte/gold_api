from flask import Flask, jsonify, render_template_string
import requests
import time

app = Flask(__name__)

HTML = """
<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>أسعار الذهب</title>
<style>
body{font-family:Arial,sans-serif;background:#111827;color:#f9fafb;margin:0;padding:24px}
.card{max-width:720px;margin:auto;background:#1f2937;border-radius:16px;padding:24px}
h1{color:#fbbf24}
table{width:100%;border-collapse:collapse;margin-top:16px}
td,th{padding:12px;border-bottom:1px solid #374151;text-align:right}
.small{color:#9ca3af}
</style>
</head>
<body>
<div class="card">
<h1>أسعار الذهب اليوم</h1>
<p>سعر الأونصة عالميًا: {{ ounce }} USD</p>
<table>
<tr><th>العيار</th><th>مصر EGP</th><th>السعودية SAR</th></tr>
<tr><td>24</td><td>{{ g24egp }}</td><td>{{ g24sar }}</td></tr>
<tr><td>21</td><td>{{ g21egp }}</td><td>{{ g21sar }}</td></tr>
</table>
<p class="small">الأسعار تقريبية، وتُحدّث من المصدر كل 5 دقائق كحد أقصى لتوفير موارد الخطة المجانية.</p>
</div>
</body>
</html>
"""

_cache={"at":0,"data":None}

def get_prices():
    if _cache["data"] and time.time()-_cache["at"]<300:
        return _cache["data"]
    gold = requests.get("https://api.gold-api.com/price/XAU", timeout=10).json()
    rates = requests.get("https://open.er-api.com/v6/latest/USD", timeout=10).json()["rates"]
    ounce = float(gold["price"])
    gram24 = ounce / 31.1035
    gram21 = gram24 * 0.875
    data={
        "ounce_usd": round(ounce, 2),
        "gram_24_egp": round(gram24 * rates["EGP"], 2),
        "gram_24_sar": round(gram24 * rates["SAR"], 2),
        "gram_21_egp": round(gram21 * rates["EGP"], 2),
        "gram_21_sar": round(gram21 * rates["SAR"], 2),
    }
    _cache.update(at=time.time(), data=data)
    return data

@app.route("/")
def home():
    try:
        p = get_prices()
    except Exception:
        return "<h1 dir=rtl>تعذر جلب الأسعار الآن، حاول بعد دقائق. التطبيق نفسه يعمل: جرّب /health</h1>", 503
    return render_template_string(HTML, ounce=p["ounce_usd"], g24egp=p["gram_24_egp"], g24sar=p["gram_24_sar"], g21egp=p["gram_21_egp"], g21sar=p["gram_21_sar"])

@app.route("/api/gold")
def api_gold():
    try:
        return jsonify(get_prices())
    except Exception:
        return jsonify({"error":"price source unavailable, try again later"}), 503

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
