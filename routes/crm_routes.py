from flask import Blueprint, render_template, request, redirect, url_for
from database import db
from models.lead import Lead

crm = Blueprint('crm', __name__)

# Render leads dashboard
@crm.route("/leads", methods=["GET"])
def leads_dashboard():
    leads = Lead.query.all()
    return render_template("leads.html", leads=leads)

# Handle adding a new lead
@crm.route("/leads/add", methods=["POST"])
def add_lead():
    name = request.form['name']
    email = request.form['email']
    source = request.form['source']
    new_lead = Lead(name=name, email=email, source=source, status='New', score=0.0)
    db.session.add(new_lead)
    db.session.commit()
    return redirect(url_for('crm.leads_dashboard'))

# Handle lead status update
@crm.route("/leads/update/<int:lead_id>", methods=["POST"])
def update_lead(lead_id):
    lead = Lead.query.get_or_404(lead_id)
    lead.status = request.form['status']
    db.session.commit()
    return redirect(url_for('crm.leads_dashboard'))
