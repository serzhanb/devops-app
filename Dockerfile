FROM python:3.10-slim

WORKDIR /app

COPY app.py /app/

RUN pip install psycopg2-binary

CMD ["python3", "app.py"]
