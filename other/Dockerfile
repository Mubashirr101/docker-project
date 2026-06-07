FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt 

COPY . .

EXPOSE 5000

ENV MESSAGE = "Hello from docker"

CMD ["python","app.py"]
