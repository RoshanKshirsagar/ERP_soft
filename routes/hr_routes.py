from flask import Blueprint, request, jsonify
from database import db
from models.employee import Employee

hr = Blueprint('hr', __name__)

# ------------------------
# 1. Get all employees or add new employee
# ------------------------
@hr.route("/employees", methods=["GET", "POST"])
def employees():
    if request.method == "GET":
        employees = Employee.query.all()
        return jsonify([e.serialize() for e in employees])

    if request.method == "POST":
        data = request.json
        new_employee = Employee(
            name=data['name'],
            email=data['email'],
            department=data.get('department', 'General'),
            role=data.get('role', 'Staff'),
            salary=data.get('salary', 0.0)
        )
        db.session.add(new_employee)
        db.session.commit()
        return jsonify({"message": "Employee added successfully"}), 201


# ------------------------
# 2. Get, update, delete single employee
# ------------------------
@hr.route("/employees/<int:id>", methods=["GET", "PUT", "DELETE"])
def employee_detail(id):
    employee = Employee.query.get_or_404(id)

    if request.method == "GET":
        return jsonify(employee.serialize())

    if request.method == "PUT":
        data = request.json
        employee.name = data.get('name', employee.name)
        employee.email = data.get('email', employee.email)
        employee.department = data.get('department', employee.department)
        employee.role = data.get('role', employee.role)
        employee.salary = data.get('salary', employee.salary)
        db.session.commit()
        return jsonify({"message": "Employee updated successfully"})

    if request.method == "DELETE":
        db.session.delete(employee)
        db.session.commit()
        return jsonify({"message": "Employee deleted successfully"})
