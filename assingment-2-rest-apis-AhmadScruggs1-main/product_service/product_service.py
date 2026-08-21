from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///products.db"
db = SQLAlchemy(app)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(80), nullable = False)
    price = db.Column(db.Float, nullable = False)
    quantity = db.Column(db.Integer, nullable = False)

with app.app_context():
    db.create_all()

@app.route("/products", methods = ["GET"])
def get_products():
    products = Product.query.all()
    return jsonify([{"id":product.id, "name":product.name, "price":product.price, "quantity":product.quantity} for product in products])

@app.route("/products/<int:product_id>", methods = ["GET"])
def get_product(product_id):
    product = Product.query.get(product_id)
    if product:
        return jsonify({"id":product.id, "name":product.name, "price":product.price, "quantity":product.quantity})
    return jsonify({"error" : "Product not found"}), 404

@app.route("/products", methods = ["POST"])
def add_product():
    data = request.get_json()
    new_product = Product(name=data["name"], price=data["price"], quantity=data["quantity"])
    db.session.add(new_product)
    db.session.commit()
    return jsonify({"message": "Product added"}), 201

if __name__ == "__main__":
    app.run(debug = True)
