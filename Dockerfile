# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Install system dependencies for browser-use and Chromium
RUN apt-get update && apt-get install -y \
    wget \
    gnupg \
    ca-certificates \
    procps \
    libnss3 \
    libatk1.0-0 \
    libatk-bridge2.0-0 \
    libcups2 \
    libdrm2 \
    libxcomposite1 \
    libxdamage1 \
    libxrandr2 \
    libgbm1 \
    libasound2 \
    libpangocairo-1.0-0 \
    libxshmfence1 \
    fonts-liberation \
    libappindicator3-1 \
    lsb-release \
    xdg-utils \
    --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

# Install Playwright browsers (as browser-use depends on it)
RUN pip install --no-cache-dir playwright browser-use langchain-google-genai pypdf2 fpdf2
RUN playwright install chromium
RUN playwright install-deps chromium

# Set the working directory
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . .

# Set environment variables
ENV PYTHONUNBUFFERED=1

# Placeholder command (to be replaced with actual execution logic)
CMD ["python", "src/cv_tailor/tailor_cv.py"]
