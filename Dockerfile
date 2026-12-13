
# 1. Use Python 3.12 lightweight Linux image
FROM python:3.12-slim

# 2. Set Python environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Set working directory inside container
WORKDIR /app

# 4. Copy Python dependency file
COPY backend/requirements.txt ./requirements.txt

# 5. Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 6. Copy backend application
COPY backend/ ./backend/

# 7. Copy frontend application
COPY frontend/ ./frontend/

# 8. Document application port
EXPOSE 5000

# 9. Configure container health check
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/health')"

# 10. Start application using Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "1", "--access-logfile", "-", "--error-logfile", "-", "backend.app:app"]