FROM python:3.12-slim
WORKDIR /app
COPY src/ ./src/
RUN useradd -m app
USER app
EXPOSE 8080
HEALTHCHECK --interval=10s --timeout=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health', timeout=3).close()"

CMD ["python", "-m", "src.http_server"]
