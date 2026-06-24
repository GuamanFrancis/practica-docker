# Imagen base ligera de Python
FROM python:3.9-slim

# Evita la creación de archivos .pyc y fuerza salida sin búfer para ver logs en tiempo real
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Establece el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copia e instala las dependencias primero para optimizar la caché de capas de Docker
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo el contenido de la aplicación al contenedor
COPY . /app/

# Expone el puerto por defecto de Flask
EXPOSE 5000

# Comando para ejecutar la aplicación
CMD ["python", "app.py"]
