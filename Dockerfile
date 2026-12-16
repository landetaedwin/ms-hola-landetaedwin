FROM python:3.12-slim

WORKDIR /app

COPY main.py .

# OpenShift lo reemplaza por un UID aleatorio; aquí evita correr como root en local.
USER 1001

EXPOSE 8000

CMD ["python", "main.py"]
