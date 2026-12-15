FROM python:3.10-slim

WORKDIR /app

COPY game_server_mock.py .
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 8000

CMD ["python", "game_server_mock.py"]