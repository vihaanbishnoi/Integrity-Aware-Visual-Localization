FROM python:3.13.5-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt ./
RUN python -m pip install --no-cache-dir -r requirements.txt
COPY src/ ./src/
COPY data/samples/ ./data/samples/
COPY policies/ ./policies/
COPY tests/ ./tests/
COPY pytest.ini ./
RUN python -m pytest -q
CMD ["python", "-m", "src.main"]
