from flask import Flask, render_template
import os
from database import db, init_db
from models.lead import Lead  # Import models for migrations

from routes.crm_routes import crm
from routes.inventory_routes import inventory
from routes.hr_routes import hr
from routes.sales_routes import sales
from routes.finance_routes import finance

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")


def create_app():
    # Config
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('SQLALCHEMY_DATABASE_URI', 'sqlite:///erp.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Initialize DB
    init_db(app)

    # Register Blueprints
    app.register_blueprint(crm)

    app.register_blueprint(inventory)
    
    app.register_blueprint(sales)

    app.register_blueprint(finance)

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
