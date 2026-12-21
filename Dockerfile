
# ==========================================
# STAGE 1: BUILDER
# ==========================================

FROM python:3.14-slim AS builder

# Environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

# Working directory
WORKDIR /app

# Create virtual environment
RUN python -m venv /opt/venv

ENV PATH="/opt/venv/bin:$PATH"

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt


# ==========================================
# STAGE 2: PRODUCTION
# ==========================================

FROM python:3.14-slim AS production

# Environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    DJANGO_SETTINGS_MODULE=myproject.settings \
    PATH="/opt/venv/bin:$PATH"

# Working directory
WORKDIR /app

# Create non-root user
RUN useradd --create-home django

# Copy virtual environment from builder
COPY --from=builder /opt/venv /opt/venv

# Copy application files
COPY --chown=django:django . .

# Switch to non-root user
USER django

# Expose application port
EXPOSE 8000

# Start Django using Gunicorn
CMD ["gunicorn", "myproject.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3"]