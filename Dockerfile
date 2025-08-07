# Step 1: Build React frontend
FROM node:18 AS frontend-builder

WORKDIR /frontend
COPY frontend/package*.json ./
RUN npm install
COPY frontend/ ./
RUN npm run build


# Step 2: Build FastAPI backend
FROM python:3.11-slim AS backend

WORKDIR /app

# Install dependencies
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy FastAPI app code
COPY app/ .

# Copy built React frontend from previous stage
COPY --from=frontend-builder /frontend/build ./frontend

# Command to run FastAPI app
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]