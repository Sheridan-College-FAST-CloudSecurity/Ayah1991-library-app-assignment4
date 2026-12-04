# Builder Stage
FROM python:3.12 AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --target=/python-packages -r requirements.txt
# Production Stage
FROM python:3.12-slim
WORKDIR /app
RUN apt-get update && apt-get install -y curl
COPY --from=builder /python-packages /python-packages
ENV PYTHONPATH=/python-packages
RUN adduser --disabled-password --gecos '' appuser
COPY . .
RUN chown -R appuser:appuser /app
USER appuser
EXPOSE 5000
CMD ["python", "app.py"]
