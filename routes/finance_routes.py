from flask import Blueprint, request, jsonify
from database import db
from models.finance import Transaction
from datetime import datetime

finance = Blueprint('finance', __name__)

# ------------------------
# 1. Get all transactions or create a new transaction
# ------------------------
@finance.route("/transactions", methods=["GET", "POST"])
def transactions():
    if request.method == "GET":
        transactions = Transaction.query.all()
        return jsonify([t.serialize() for t in transactions])

    if request.method == "POST":
        data = request.json
        new_transaction = Transaction(
            type=data['type'],  # 'income' or 'expense'
            description=data.get('description', ''),
            amount=data['amount'],
            transaction_date=datetime.utcnow()
        )
        db.session.add(new_transaction)
        db.session.commit()
        return jsonify({"message": "Transaction added successfully"}), 201


# ------------------------
# 2. Get, update, delete a single transaction
# ------------------------
@finance.route("/transactions/<int:id>", methods=["GET", "PUT", "DELETE"])
def transaction_detail(id):
    transaction = Transaction.query.get_or_404(id)

    if request.method == "GET":
        return jsonify(transaction.serialize())

    if request.method == "PUT":
        data = request.json
        transaction.type = data.get('type', transaction.type)
        transaction.description = data.get('description', transaction.description)
        transaction.amount = data.get('amount', transaction.amount)
        db.session.commit()
        return jsonify({"message": "Transaction updated successfully"})

    if request.method == "DELETE":
        db.session.delete(transaction)
        db.session.commit()
        return jsonify({"message": "Transaction deleted successfully"})


# ------------------------
# 3. Monthly profit/loss summary
# ------------------------
@finance.route("/finance/summary")
def finance_summary():
    current_month = datetime.utcnow().month
    transactions = Transaction.query.filter(db.extract('month', Transaction.transaction_date) == current_month).all()

    total_income = sum(t.amount for t in transactions if t.type == 'income')
    total_expense = sum(t.amount for t in transactions if t.type == 'expense')
    profit_loss = total_income - total_expense

    return jsonify({
        "month": current_month,
        "total_income": total_income,
        "total_expense": total_expense,
        "profit_or_loss": profit_loss
    })
