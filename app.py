import os
from flask import Flask, request, jsonify

app = Flask(__name__)

SECRET = os.environ.get("SECRET", "change-me-123")
last = {"ip": None, "device": None, "count": 0}

@app.route("/")
def index():
    forwarded = request.headers.get("X-Forwarded-For", "")
    ip = forwarded.split(",")[0].strip() if forwarded else request.remote_addr
    ua = request.headers.get("User-Agent", "")[:150]
    last["ip"] = ip
    last["device"] = ua
    last["count"] += 1
    print(f"[زيارة] {ip}", flush=True)
    return "تم، يمكنك إغلاق الصفحة."

@app.route("/check")
def check():
    if request.args.get("key") != SECRET:
        return "forbidden", 403
    return jsonify(last)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 7860)))