import os
from flask import Flask, redirect, request, send_from_directory

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, static_folder=BASE_DIR, static_url_path="")

@app.route("/generate_204")
@app.route("/gen_204")
@app.route("/hotspot-detect.html")
@app.route("/library/test/success.html")
@app.route("/ncsi.txt")
@app.route("/connecttest.txt")
def captive_probe():
    return redirect("http://192.168.4.1/", code=302)

@app.route("/")
def index():
    html_path = os.path.join(BASE_DIR, "demo_login.html")
    if not os.path.exists(html_path):
        return "demo_login.html not found in ~/fish", 404
    return send_from_directory(BASE_DIR, "demo_login.html")

@app.errorhandler(404)
def fallback_redirect(e):
    if request.path in ("/", "/demo_login.html"):
        return "Page not found", 404
    if request.host != "192.168.4.1":
        return redirect("http://192.168.4.1/", code=302)
    return "Not found", 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80, debug=False)