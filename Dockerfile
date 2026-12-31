FROM python:3.11-slim
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py train.py index.html ./
RUN python train.py
ARG MODEL_VERSION=dev
ENV MODEL_VERSION=$MODEL_VERSION
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
