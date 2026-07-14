# Sheep Compendium Documentation

## Project Overview
This project is a small FastAPI application built with test-driven development. It stores sheep records in an in-memory database and exposes endpoints to create, read, update, and delete sheep.

The app uses these core files:

- `main.py` for the FastAPI routes
- `models/models.py` for the Pydantic sheep model
- `models/db.py` for the in-memory sheep database
- `tests/test_main.py` for the pytest test cases

## Code Explanation

### `models/models.py`
This file defines the `Sheep` data model using Pydantic. Each sheep has:

- `id`: unique integer identifier
- `name`: the sheep's name
- `breed`: the sheep's breed
- `sex`: the sheep's sex

Pydantic validates request and response data so the API only accepts properly structured sheep objects.

### `models/db.py`
This file holds the in-memory sheep database. The database is a Python dictionary that maps sheep IDs to `Sheep` objects.

The initial data includes:

- `Spice`, a Gotland sheep with ID `1`
- `Esther`, a Border Leicester sheep with ID `2`

Because the database is in memory, data resets when the app restarts.

### `main.py`
This is the application entry point. It creates the FastAPI app and defines these routes:

- `GET /` returns a simple welcome message
- `GET /sheep/{sheep_id}` returns one sheep by ID
- `GET /sheep` returns all sheep in the database
- `POST /sheep` adds a new sheep
- `PUT /sheep/{sheep_id}` updates an existing sheep
- `DELETE /sheep/{sheep_id}` removes a sheep

Each route checks whether the requested sheep exists before returning or changing data. If the sheep does not exist, the app returns a `404` error.

### `tests/test_main.py`
This file contains the pytest test cases for the API. The tests use `TestClient` from FastAPI to simulate HTTP requests without running a real server.

The tests verify that:

- the app can retrieve a sheep by ID
- the app can return all sheep
- the app can add a sheep
- the app can update a sheep
- the app can delete a sheep

A pytest fixture resets the in-memory database before and after each test so the tests stay isolated and do not affect each other.

## Demonstration Steps

### 1. Run the test suite
From the project root, run:

```bash
pytest
```

Expected result:

- all tests pass
- the current suite should show `5 passed`

### 2. Start the API server
Run:

```bash
uvicorn main:app --reload
```

Then open:

```text
http://127.0.0.1:8000/docs
```

### 3. Try the endpoints in Swagger UI
Use the `Try it out` button in the `/docs` page to test the API.

Suggested demo sequence:

1. `GET /sheep/1` to view Spice
2. `POST /sheep` to add a new sheep
3. `PUT /sheep/{sheep_id}` to update an existing sheep
4. `DELETE /sheep/{sheep_id}` to remove a sheep
5. `GET /sheep` to confirm the list changed

## Screenshot Placeholders
Replace the placeholders below with your actual screenshots.

### Screenshot 1: Project Structure
![Project structure screenshot](screenshots/project-structure.png)

### Screenshot 2: Passing Pytest Output
![Pytest passing screenshot](screenshots/pytest-passing.png)

### Screenshot 3: Swagger UI GET Request
![Swagger GET screenshot](screenshots/swagger-get.png)

### Screenshot 4: Swagger UI POST Request
![Swagger POST screenshot](screenshots/swagger-post.png)

### Screenshot 5: Swagger UI PUT or DELETE Request
![Swagger update/delete screenshot](screenshots/swagger-update-delete.png)

## Notes
If you are submitting this for class, include the screenshots that show:

- your final file structure
- pytest passing
- the GET request working in Swagger UI
- the POST request adding a sheep
- any update or delete demonstration required by the extra credit

You can also rename the screenshot files to match whatever naming convention your instructor prefers.
