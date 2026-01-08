# Todo Application Specification v1.0

## Overview
This specification defines the core functionality for an in-memory console-based todo application. The application must implement the five basic CRUD operations: Add, Delete, Update, View, and Mark Complete.

## Features

### 1. Add Todo
- Command: `add "description"`
- Functionality: Add a new todo item with the given description
- Requirements:
  - Each todo must have a unique ID
  - Description must be non-empty
  - New todos are created with 'incomplete' status
  - The application should return a confirmation with the new todo's ID

### 2. Delete Todo
- Command: `delete <id>`
- Functionality: Remove a todo item by its ID
- Requirements:
  - Must validate that the ID exists
  - Should return a confirmation message upon successful deletion
  - Should return an error if the ID does not exist

### 3. Update Todo
- Command: `update <id> "new description"`
- Functionality: Modify the description of an existing todo
- Requirements:
  - Must validate that the ID exists
  - New description must be non-empty
  - Should return a confirmation upon successful update
  - Should return an error if the ID does not exist

### 4. View Todos
- Command: `list` (or `view`)
- Functionality: Display all todos with their status and ID
- Requirements:
  - Show all todos in a readable format
  - Display ID, description, and completion status
  - Format should be clear and easy to read

### 5. Mark Complete/Incomplete
- Command: `complete <id>` or `incomplete <id>`
- Functionality: Toggle the completion status of a todo
- Requirements:
  - Must validate that the ID exists
  - `complete` command should set status to complete
  - `incomplete` command should set status to incomplete
  - Should return a confirmation upon successful status change

## Data Model
- Todo ID: Integer (auto-incrementing)
- Description: String (non-empty)
- Status: Boolean (true for complete, false for incomplete)
- Created: Timestamp (when the todo was added)

## Error Handling
- Invalid commands should return helpful error messages
- Invalid IDs should return appropriate error messages
- Empty descriptions should return appropriate error messages

## CLI Interface
The application should run in the console and accept commands in the format:
`python -m src.main [command] [args]`