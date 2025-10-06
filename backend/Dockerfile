FROM python:3.12-slim

WORKDIR /app

# Copy dependency files from parent (root)
COPY ../pyproject.toml ../uv.lock* ./

RUN pip install uv
RUN uv sync --frozen

# Copy all backend files
COPY . .

# Expose FastAPI port
EXPOSE 8000

# Run FastAPI via uv
CMD ["uv", "run", "main.py", "--host", "0.0.0.0", "--port", "8000"]
