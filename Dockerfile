FROM python:3.11-slim

LABEL org.opencontainers.image.title="trading-bot"
LABEL org.opencontainers.image.description="Autonomous trading bot service"
LABEL org.opencontainers.image.source="https://github.com/ricardomamonxd/convercin-de-unidades-2"

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

# Install system packages needed for common data libraries.
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        build-essential \
        git \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml README.md ./
COPY src ./src

RUN python -m pip install --upgrade pip \
    && python -m pip install .

COPY requirements-dev.txt ./

CMD ["python", "-m", "tradingbot"]
