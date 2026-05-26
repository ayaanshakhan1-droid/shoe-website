from flask import Flask, render_template

app = Flask(__name__)

products = [
    {
        "name": "Nike Air Max",
        "price": "$120",
        "image": "images/shoe1.jpg"
    },
    {
        "name": "Adidas Runner",
        "price": "$100",
        "image": "images/shoe2.jpg"
    },
    {
        "name": "Puma Sport",
        "price": "$90",
        "image": "images/shoe3.jpg"
    }
]

@app.route('/')
def home():
    return render_template("index.html", products=products)

if __name__ == '__main__':
    app.run(debug=True)