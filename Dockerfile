# Use Python 3.11 as the base image
FROM python:3.11-slim

# Set the working directory
WORKDIR /app

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Expose backend and frontend ports
EXPOSE 8000 8501

# Start the FastAPI backend by default
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
