FROM python:3.12-slim

WORKDIR /app
ENV PYTHONPATH=/app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN pip install --no-cache-dir \
    torch==2.9.0 \
    torchvision==0.24.0 \
    --index-url https://download.pytorch.org/whl/cpu

COPY requirements.txt .

RUN grep -vE '^(torch|torchvision)==' requirements.txt \
    > /tmp/app-requirements.txt \
    && pip install --no-cache-dir -r /tmp/app-requirements.txt

COPY app/ ./app/
COPY models/ ./models/

EXPOSE 8501

CMD ["streamlit","run","app/main.py","--server.address=0.0.0.0","--server.port=8501","--server.headless=true"]