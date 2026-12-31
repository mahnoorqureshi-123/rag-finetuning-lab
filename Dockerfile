FROM python:3.12-slim

WORKDIR /app

COPY rag_app.py .
COPY docs/ ./docs/

CMD ["python", "rag_app.py"]
