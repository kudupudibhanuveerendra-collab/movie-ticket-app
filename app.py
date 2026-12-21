from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Movie Ticket Booking</h1><p>Avengers - 10 AM</p><p>Avatar - 2 PM</p><button>Book Now</button>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
