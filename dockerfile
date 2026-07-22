FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt
COPY src/ ./src/

CMD ["python", "src/main.py"]

#run this to put the data in same workspace docker run --env-file .env -v ${PWD}/datas:/app/datas sample