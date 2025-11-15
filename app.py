import sys
print("Python path:", sys.executable)

from flask import Flask, render_template

print("Starting Flask...")

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    print("Running on port 5000")
    app.run(debug=True, port=5000)
