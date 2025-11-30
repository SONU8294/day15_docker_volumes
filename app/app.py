from flask import Flask
import redis
import os

app = Flask(__name__)

redis_host = os.environ.get("REDIS_HOST", "localhost")
r = redis.Redis(host=redis_host, port=6379, db=0)

@app.route('/')
def index():
    r.incr('visits')  # Increment counter
    return f"Total visits: {r.get('visits').decode('utf-8')}"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
