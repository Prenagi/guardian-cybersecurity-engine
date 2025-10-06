# Guardian Cybersecurity Engine Docker Configuration

FROM python:3.9-slim

# Metadata
LABEL maintainer="Guardian Cybersecurity Team <bruinnecessties@gmail.com>"
LABEL description="Biblical cybersecurity protection through sacred mathematics"
LABEL version="1.0.0"
LABEL license="MIT"

# Set environment variables
ENV PYTHONIOENCODING=utf-8
ENV PYTHONUNBUFFERED=1
ENV DEBIAN_FRONTEND=noninteractive

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    libpcap-dev \
    tcpdump \
    net-tools \
    curl \
    wget \
    git \
    && rm -rf /var/lib/apt/lists/*

# Create non-root user for security
RUN groupadd -r guardian && \
    useradd -r -g guardian -d /app -s /bin/bash guardian

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Set ownership
RUN chown -R guardian:guardian /app

# Switch to non-root user
USER guardian

# Create necessary directories
RUN mkdir -p /app/logs /app/config /app/data

# Expose ports
EXPOSE 8080 8090

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import sys; sys.path.append('src'); sys.path.append('semantic_substrate_engine_v2/src'); from guardian_engine import GuardianCybersecurityEngine; GuardianCybersecurityEngine()" || exit 1

# Default command
CMD ["python", "quick_test.py"]
