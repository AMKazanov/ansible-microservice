FROM python:3.12-slim

WORKDIR /app

COPY metrics_server.py /app/

RUN pip install prometheus_client

EXPOSE 8080

CMD ["python", "metrics_server.py"]
