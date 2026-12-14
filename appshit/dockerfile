FROM python:3.15-slim

WORKDIR /app

RUN pip install streamlit \
    && apt-get update \
    && apt-get -y install libpq-dev gcc \
    && pip install psycopg2

COPY back.py .
COPY front.py .

EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

ENTRYPOINT ["streamlit", "run", "front.py", "--server.port=8501", "--server.address=0.0.0.0"]