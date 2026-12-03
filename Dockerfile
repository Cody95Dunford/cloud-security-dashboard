# 1. Start with an official Python 3.12 image
FROM python:3.12-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Configure Python behavior
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV DATABASE_URL=sqlite:////data/security_dashboard.db

# 4. Copy the dependency list into the container
COPY requirements.txt .

# 5. Install the application dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 6. Copy the application source code
COPY app/ ./app/

# 7. Document the port used by the application
EXPOSE 8000

# 8. Start the FastAPI application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
