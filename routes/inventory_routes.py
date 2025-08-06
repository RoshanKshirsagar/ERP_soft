from flask import Blueprint, request, jsonify
from database import db
from models.product import Product

inventory = Blueprint('inventory', __name__)

# ------------------------
# 1. Get all products or create new product
# ------------------------
@inventory.route("/products", methods=["GET", "POST"])
def products():
    if request.method == "GET":
        products = Product.query.all()
        return jsonify([p.serialize() for p in products])

    if request.method == "POST":
        data = request.json
        new_product = Product(
            name=data['name'],
            category=data.get('category', 'General'),
            price=data['price'],
            stock=data['stock']
        )
        db.session.add(new_product)
        db.session.commit()
        return jsonify({"message": "Product created successfully"}), 201


# ------------------------
# 2. Get, update, delete single product
# ------------------------
@inventory.route("/products/<int:id>", methods=["GET", "PUT", "DELETE"])
def product_detail(id):
    product = Product.query.get_or_404(id)

    if request.method == "GET":
        return jsonify(product.serialize())

    if request.method == "PUT":
        data = request.json
        product.name = data.get('name', product.name)
        product.category = data.get('category', product.category)
        product.price = data.get('price', product.price)
        product.stock = data.get('stock', product.stock)
        db.session.commit()
        return jsonify({"message": "Product updated successfully"})

    if request.method == "DELETE":
        db.session.delete(product)
        db.session.commit()
        return jsonify({"message": "Product deleted successfully"})


# ------------------------
# 3. Low stock alerts
# ------------------------
@inventory.route("/products/low-stock")
def low_stock():
    threshold = int(request.args.get('threshold', 5))
    low_stock_items = Product.query.filter(Product.stock <= threshold).all()
    return jsonify([p.serialize() for p in low_stock_items])
