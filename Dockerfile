FROM python:3.9-slim
WORKDIR /usr/src/app
COPY . .
RUN pip install --no-cache-dir flask
EXPOSE 8090
CMD ["python", "html.py"]
