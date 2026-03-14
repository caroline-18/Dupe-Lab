FROM python:3.10-slim

# System dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project
COPY . .

# Collect static files
RUN SECRET_KEY=dummy-secret-key-for-build python manage.py collectstatic --noinput

EXPOSE 8000

CMD gunicorn ai_skincare_dupe_finder.wsgi --bind 0.0.0.0:$PORT --workers 2 --timeout 120