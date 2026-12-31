from flask import Flask; app = Flask(__name__); app.route("/")(lambda: "Hello from GitHub Actions!"); app.run(host="0.0.0.0", port=5000)
