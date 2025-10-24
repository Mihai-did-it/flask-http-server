# Flask HTTP Server

A lightweight Flask-based web server that handles HTTP requests and returns structured JSON responses.  
It was built to practice defining routes, handling GET/POST methods, and returning the correct HTTP status codes for each case.

## Overview
The app defines several REST-style endpoints under `/hello` and `/test`.  
Each endpoint demonstrates how Flask processes different types of HTTP requests, extracts parameters, and returns consistent JSON output.

## Features
- **GET /hello** → Returns `{ "message": "world" }`  
- **POST /hello/<name>** → Returns `{ "message": "Hi, <name>." }`  
- **GET /test** → Returns `{ "message": "test is successful" }`  
- **POST /test?msg=<message>** → Returns `{ "message": "<message>" }`  
- Handles invalid routes and unsupported methods with proper status codes (`200`, `400`, `405`).

## What It Demonstrates
- Basic Flask routing (`@app.route`)  
- Handling GET and POST requests separately  
- Reading query parameters from requests  
- Returning JSON responses with `jsonify()`  
- Using HTTP status codes to indicate request validity  

## Testing
The provided `test_hw1.py` file uses Python’s `unittest` and `requests` libraries to verify:
- Correct routes and outputs  
- Proper handling of parameters  
- Accurate HTTP status codes for each request

Run tests:
```bash
python3 test_hw1.py