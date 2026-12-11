FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
# Inside a container the server has to listen on every interface; publish the port only where you mean to.
ENV AIHOUSE_HOST=0.0.0.0 AIHOUSE_PORT=8765 PYTHONUNBUFFERED=1
EXPOSE 8765
CMD ["python", "server.py"]
