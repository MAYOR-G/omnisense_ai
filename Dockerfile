# 1. Base Image: Start with a lightweight Linux + Python 3.11
FROM python:3.11-slim

# 2. Set the Working Directory inside the container
WORKDIR /app

# 3. Copy dependencies first (Optimization: Docker caches this layer)
COPY requirements.txt .

# 4. Install dependencies
# no-cache-dir keeps the image small
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of your application code
COPY . .

# 6. Expose the port the app runs on
EXPOSE 8000

# 7. Command to run the application
# We use "0.0.0.0" to allow external connections (required for Cloud)
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]