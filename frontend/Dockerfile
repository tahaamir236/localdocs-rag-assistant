FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy dependency files from parent (root)
COPY ../pyproject.toml ../uv.lock* ./

# Install dependencies
RUN pip install uv
RUN uv sync --frozen

# Copy all frontend files (inside frontend/)
COPY . .

# Expose Streamlit port
EXPOSE 8501

# Run Streamlit
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
