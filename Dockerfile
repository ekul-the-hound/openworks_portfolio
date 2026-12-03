# OpenWorks remote MCP server (for ChatGPT on the web / Claude remote connectors)
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY openworks ./openworks
COPY connections.example.json local-events.example.csv ./
ENV OPENWORKS_DATA=/data OPENWORKS_DB=/data/openworks.db PYTHONUNBUFFERED=1
VOLUME ["/data"]
EXPOSE 8000
# Login is required when listening publicly: set OPENWORKS_AUTH_MODE=oauth (+ issuer/audience/public URL)
CMD ["python", "-m", "openworks.server", "--http", "--host", "0.0.0.0", "--port", "8000"]
