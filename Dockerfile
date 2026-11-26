FROM python:3.12-slim-bookworm

WORKDIR /app

COPY run.py .
COPY app ./app
COPY ./requirements.txt .

RUN pip install -r requirements.txt

CMD ["python","run.py"]