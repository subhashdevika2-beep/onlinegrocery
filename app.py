from flask import Flask, render_template
app=Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/test.html")
def test(id):
    return render_template("test.html")
if __name__=="__main__":
    app.run(debug=True)
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Products</h1>
    <a href='/add/1'><button>Add to Cart</button></a>
    """

@app.route("/add/<int:id>")
def add(id):
    return f"SUCCESS: Product {id} added"

if __name__ == "__main__":
    app.run(debug=True)
