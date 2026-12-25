# REST API - Task 3
Flask REST API with SQLite database and CRUD operations.
## Run
pip install -r requirements.txt
python app.py
## Data Model
User: id, name, email
## Endpoints
GET /users - Get all users
GET /users/<id> - Get user by ID
POST /users - Create user, body: {"name":"Ravi","email":"ravi@gmail.com"}
PUT /users/<id> - Update user
DELETE /users/<id> - Delete user