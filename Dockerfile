FROM python:3.12-slim
ARG APP_VERSION=dev
ENV APP_VERSION=${APP_VERSION}
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY demo ./demo
EXPOSE 8000
CMD ["gunicorn", "-b", "0.0.0.0:8000", "demo.main:app"]