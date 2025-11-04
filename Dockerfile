# Use official Python image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy the current directory contents into the container
COPY . .

# Run the Python script
CMD ["python", "app.py"]
