from database import db
from datetime import datetime

class Sale(db.Model):
    __tablename__ = 'sales'

    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, nullable=False)   # In future, can use db.ForeignKey('product.id')
    customer_name = db.Column(db.String(150), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    total_amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(50), default="Pending")  # e.g., Pending, Paid, Cancelled
    sale_date = db.Column(db.DateTime, default=datetime.utcnow)

    def serialize(self):
        """Return a dictionary representation of the Sale record"""
        return {
            "id": self.id,
            "product_id": self.product_id,
            "customer_name": self.customer_name,
            "quantity": self.quantity,
            "total_amount": self.total_amount,
            "status": self.status,
            "sale_date": self.sale_date.isoformat() if self.sale_date else None
        }
