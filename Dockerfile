
FROM python:3.11-slim

COPY ./requirements.txt /app/requirements.txt
COPY ./model.onnx /app/model.onnx
COPY ./app.py /app/app.py
WORKDIR ./app

RUN apt-get update && apt-get install gcc libffi-dev -y

RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 8080

CMD ["uvicorn", "--host", "0.0.0.0", "--port", "8080", "app:app"]
