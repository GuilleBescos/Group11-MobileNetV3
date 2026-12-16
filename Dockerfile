FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Instalar PyTorch para CPU
RUN pip install --no-cache-dir \
    torch==2.9.1 \
    torchvision==0.24.0 \
    --index-url https://download.pytorch.org/whl/cpu

# Copiar dependencias
COPY requirements.txt .

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copiar aplicación y modelo
COPY app/ ./app/
COPY models/ ./models/

# Puerto de Streamlit
EXPOSE 8501

# Ejecutar aplicación
CMD ["streamlit", "run", "app/main.py", \
     "--server.address=0.0.0.0", \
     "--server.port=8501", \
     "--server.headless=true"]