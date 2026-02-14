#!/bin/bash
# Start Agent Zero container if not running
PROJECT_NAME="agent-zero"
IMAGEable="agent0ai/agent-zero"
PORT="8080"

# Check if container exists
if [ "$(docker ps -aq -f name=$PROJECT_NAME)" ]; then
    if [ ! "$(docker ps -q -f name=$PROJECT_NAME)" ]; then
        echo "Starting existing Agent Zero container..."
        docker start $PROJECT_NAME
    fi
else
    echo "Creating and starting new Agent Zero container..."
    docker run -d -p $PORT:80 --name $PROJECT_NAME $IMAGEable
fi

echo "Agent Zero is running!"
echo "Opening web interface at http://localhost:$PORT..."
xdg-open http://localhost:$PORT

# Keep terminal open for a bit or until user keypress if needed
read -p "Press Enter to close this terminal (Agent Zero will continue running mostly likely)..."
