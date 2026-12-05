FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

COPY model.pkl /app/model.pkl
COPY inference.py /app/inference.py

RUN mkdir -p /input/data /output

CMD ["python", "/app/inference.py"]
