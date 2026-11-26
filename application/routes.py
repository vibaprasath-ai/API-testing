from flask import request, jsonify, redirect
from modules import db, employee

def register(app):

    @app.route('/')
    def Home():
        return redirect('/')

    @app.route('/employee', methods=['GET'])
    def get_employee():
        """
        Get all employees
        ---
        tags:
          - Employee
        responses:
           200:
             description: List of all employees
        """
        employees = employee.query.all()
        result = [{'id' : e.id, 'name' : e.name, 'age' : e.age} for e in employees]
        return jsonify(result), 200

    @app.route('/employee', methods=['POST'])
    def app_employee():
        """
        Add new employee
        ---
        tags:
          - Employee
        consumes:
          - application/json
        parameters:
          - name: employee
            in: body
            required: true
            schema:
              type: object
              required:
                - name
                - age
              properties:
                name:
                  type: string
                  example: ram
                age:
                  type: integer
                  example: 20
        responses:
           201:
            description: Employee added successfully
        """
        data = request.get_json(silent=True)
        name = data.get('name')
        age = data.get('age')
        new_employee = employee(name=name, age=age)

        db.session.add(new_employee)
        db.session.commit()
        return jsonify({'Message' : 'Employee is added', 'id' : new_employee.id}), 201

    @app.route('/employee/<int:id>', methods=['DELETE'])
    def delete_employee(id):
        """
        Delete a employee by ID
        ---
        tags: 
          - Employee
        parameters:
          - name: id
            in: path
            type: integer
            required: true
            description: Employee ID
        responses:
          200:
            description: Employee is deleted
          404:
            description: Employee not found
        """
        employeedata = db.session.get(employee, id)
        if not employee:
            return jsonify({'Message' : 'Employee ID not found'}), 404

        db.session.delete(employeedata)
        db.session.commit()
        return jsonify({'Message' : 'Employee is deleted successfully'}), 200