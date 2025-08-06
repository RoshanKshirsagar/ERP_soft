from flask import Blueprint, request, jsonify
from database import db
from models.sale import Sale
from datetime import datetime

sales = Blueprint('sales', __name__)

# ------------------------
# 1. Get all sales or create a new sale
# ------------------------
@sales.route("/sales", methods=["GET", "POST"])
def sales_list():
    if request.method == "GET":
        sales_data = Sale.query.all()
        return jsonify([s.serialize() for s in sales_data])

    if request.method == "POST":
        data = request.json
        new_sale = Sale(
            product_id=data['product_id'],
            customer_name=data['customer_name'],
            quantity=data['quantity'],
            total_amount=data['total_amount'],
            status=data.get('status', 'Pending'),
            sale_date=datetime.utcnow()
        )
        db.session.add(new_sale)
        db.session.commit()
        return jsonify({"message": "Sale recorded successfully"}), 201


# ------------------------
# 2. Get, update, delete a single sale
# ------------------------
@sales.route("/sales/<int:id>", methods=["GET", "PUT", "DELETE"])
def sale_detail(id):
    sale = Sale.query.get_or_404(id)

    if request.method == "GET":
        return jsonify(sale.serialize())

    if request.method == "PUT":
        data = request.json
        sale.quantity = data.get('quantity', sale.quantity)
        sale.total_amount = data.get('total_amount', sale.total_amount)
        sale.status = data.get('status', sale.status)
        db.session.commit()
        return jsonify({"message": "Sale updated successfully"})

    if request.method == "DELETE":
        db.session.delete(sale)
        db.session.commit()
        return jsonify({"message": "Sale deleted successfully"})


# ------------------------
# 3. Monthly revenue summary
# ------------------------
@sales.route("/sales/revenue-summary")
def revenue_summary():
    current_month = datetime.utcnow().month
    sales_data = Sale.query.filter(db.extract('month', Sale.sale_date) == current_month).all()

    total_revenue = sum(s.total_amount for s in sales_data)
    total_sales = len(sales_data)

    return jsonify({
        "month": current_month,
        "total_sales": total_sales,
        "total_revenue": total_revenue
    })
