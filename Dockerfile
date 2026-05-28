# syntax=docker/dockerfile:1
FROM python:3.11-slim AS builder

WORKDIR /app

# Install uv for faster dependency installation
RUN pip install uv

# Copy dependency files
COPY pyproject.toml uv.lock ./

# Install dependencies
RUN uv sync --frozen --no-install-project

# Production stage
FROM python:3.11-slim AS runtime

WORKDIR /app

# Copy virtual environment from builder
COPY --from=builder /app/.venv /app/.venv

# Install uv for MCP server tools (terminal_server requires it)
RUN pip install uv

# Copy project code
COPY agents/ ./agents/
COPY mcp/ ./mcp/
COPY utilities/ ./utilities/
COPY app/ ./app/

# Set environment variables
ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

# Expose ports
EXPOSE 8000 10000 10001

# Default command (can be overridden in docker-compose)
CMD ["python", "-m", "agents.host_agent", "--host", "0.0.0.0", "--port", "10001"]
