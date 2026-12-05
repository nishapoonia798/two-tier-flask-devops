
# 1. Use Python as the base image
FROM python:3.12-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy dependency file
COPY requirements.txt .

# 4. Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy application files
COPY app/ ./app/

# 6. Expose Flask application port
EXPOSE 5001

# 7. Start Flask application
CMD ["python", "-m", "flask", "--app", "app.app", "run", "--host=0.0.0.0", "--port=5001"]
