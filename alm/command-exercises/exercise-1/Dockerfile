FROM python:3.12.16-slim

WORKDIR /app
COPY app.py .

WORKDIR /tmp
COPY tst.py .
COPY sh-tst.sh . 

WORKDIR /app

EXPOSE 8080

ENTRYPOINT ["python", "app.py"]
