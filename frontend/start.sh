#!/bin/bash

echo "Starting Bereke Mentor Frontend..."
echo ""

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "Installing dependencies..."
    npm install
fi

# Create .env if not exists
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    echo "REACT_APP_API_URL=http://localhost:8000" > .env
fi

# Start dev server
echo ""
echo "Starting React dev server on http://localhost:3000"
echo ""
npm start

