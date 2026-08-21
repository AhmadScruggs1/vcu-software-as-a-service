from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

user_cart = {}

@app.route("/cart/<int:user_id>", methods = ["GET"])
def get_cart(user_id):
    cart = user_cart.get(user_id, [])
    total_price = sum([item["price"] * item["quantity"] for item in cart])
    return jsonify({"cart":cart, "total_price": total_price})

@app.route("/cart/<int:user_id>/add/<int:product_id>", methods = ["POST"])
def add_to_cart(user_id, product_id):
    product_response = requests.get(f"https://product-service-yn0y.onrender.com/products/{product_id}")
    if product_response.status_code == 404:
        return jsonify({"error" : "Product not found"}), 404
    product = product_response.json()

    quantity = request.get_json().get("quantity", 1)
    cart = user_cart.get(user_id, [])
    cart.append({"product_id":product_id, "name":product["name"], "price":product["price"], "quantity":product["quantity"]})
    user_cart[user_id] = cart
    return jsonify({"message":"Product added to cart"}), 201

@app.route("/cart/<int:user_id>/remove/<int:product_id>", methods = ["POST"])
def remove_from_cart(user_id, product_id):
    cart = user_cart.get(user_id, [])
    cart = [item for item in cart if item["product_id"] != product_id]
    user_cart[user_id] = cart
    return jsonify({"message":"Product removed from cart"}), 200

if __name__ == "__main__":
    app.run(debug = True, port=5001)


