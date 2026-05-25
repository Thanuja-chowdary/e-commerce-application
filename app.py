from flask import Flask

app = Flask(__name__)

products = [
    "Mobile",
    "Laptop",
    "Headphones"
]

@app.route("/")
def home():

    html = """
    <h1>My E-Commerce Store</h1>

    <a href='/products'>
    View Products
    </a>
    """

    return html


@app.route("/products")
def products_page():

    html="<h2>Products</h2>"

    for p in products:
        html += f"<p>{p}</p>"

    return html


if __name__=="__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )
