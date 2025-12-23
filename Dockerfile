# 1. Base image (lightweight Python)
FROM python:3.12-slim

# 2. Set working directory inside container
WORKDIR /app

# 3. Copy dependency list
COPY requirements.txt .

# 4. Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy project files
COPY etl/ etl/
COPY sql/ sql/

# 6. Run ETL script
CMD ["python", "etl/main.py"]

