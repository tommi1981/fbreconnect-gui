FROM mcr.microsoft.com/playwright/python:latest

WORKDIR /app
COPY reconnect.py .

# Install dependencies if any (Playwright already included)
RUN pip install --no-cache-dir playwright

# Ensure Playwright browsers installed
RUN playwright install

CMD ["python", "reconnect.py"]
