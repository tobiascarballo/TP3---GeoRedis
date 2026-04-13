# Usamos una imagen liviana de Python
FROM python:3.10-slim

# Carpeta de trabajo adentro del contenedor
WORKDIR /app

# Copiamos e instalamos las librerías
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el resto del código
COPY . .

# Comando para arrancar la API
CMD ["python", "app.py"]