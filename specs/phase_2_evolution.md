# Phase 2 Evolution: Transition from CLI to RESTful API

## Overview
This specification defines the transition of the todo application from a CLI-based system to a web-based RESTful API. The API will maintain compatibility with the JSON data format established in Phase I while providing HTTP endpoints for all core functionality.

## Goals
- Expose all Phase I functionality through RESTful API endpoints
- Maintain backward compatibility with Phase I JSON data format
- Use FastAPI for implementation due to its automatic API documentation and type validation
- Preserve all existing data stored in the todos.json file

## API Endpoints

### GET /todos
- Functionality: Retrieve all todos
- Response: Array of todo objects in the same format as Phase I
- Status Code: 200 OK

### POST /todos
- Functionality: Create a new todo
- Request Body: JSON object with "description" field
- Response: Created todo object with assigned ID
- Status Codes: 201 Created, 400 Bad Request (for invalid input)

### GET /todos/{id}
- Functionality: Retrieve a specific todo by ID
- Path Parameter: id (integer)
- Response: Todo object
- Status Codes: 200 OK, 404 Not Found

### PUT /todos/{id}
- Functionality: Update an existing todo's description
- Path Parameter: id (integer)
- Request Body: JSON object with "description" field
- Response: Updated todo object
- Status Codes: 200 OK, 400 Bad Request (for invalid input), 404 Not Found

### DELETE /todos/{id}
- Functionality: Delete a specific todo by ID
- Path Parameter: id (integer)
- Response: Success message
- Status Codes: 200 OK, 404 Not Found

### PATCH /todos/{id}/complete
- Functionality: Mark a todo as complete
- Path Parameter: id (integer)
- Response: Updated todo object
- Status Codes: 200 OK, 404 Not Found

### PATCH /todos/{id}/incomplete
- Functionality: Mark a todo as incomplete
- Path Parameter: id (integer)
- Response: Updated todo object
- Status Codes: 200 OK, 404 Not Found

## Data Model
- Same structure as Phase I:
  - id: Integer (unique identifier)
  - description: String (non-empty)
  - completed: Boolean (true for complete, false for incomplete)
  - created: ISO 8601 timestamp string

## Implementation Requirements
- Use FastAPI framework with Pydantic models
- Implement proper error handling with appropriate HTTP status codes
- Include automatic API documentation (Swagger UI)
- Maintain the same validation rules as Phase I
- Preserve existing todos.json file for data persistence
- Support both in-memory and file-based storage options

## Testing Requirements
- Unit tests for all API endpoints
- Integration tests to verify data persistence
- Validation that Phase I data can be properly loaded and accessed via API
- Test backward compatibility with existing JSON format