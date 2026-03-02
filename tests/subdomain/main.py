from flask import Flask

app = Flask(__name__)

# Main domain route
@app.route("/")
def main_domain():
    return "This is the main domain!"

# Subdomain route
@app.route("/", subdomain="url")
def api_subdomain():
    return "This is the API subdomain!"

if __name__ == "__main__":
    app.config["SERVER_NAME"] = "tomchienxu.test"  # Replace with your domain
    app.run(debug=True)
