from flask import Flask, render_template
import requests

app = Flask(__name__)

@app.route("/")
def home():
    url = "https://official-joke-api.appspot.com/random_joke"
    response = requests.get(url)
    
    joke = response.json()
    
    setup = joke["setup"]
    punchline = joke["punchline"]

    return render_template("index.html", setup=setup, punchline=punchline)

if __name__ == "__main__":
    app.run(debug=True)