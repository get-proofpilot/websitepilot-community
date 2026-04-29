FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src
COPY scripts ./scripts
COPY templates ./templates
COPY examples ./examples
RUN pip install --no-cache-dir -e .
CMD ["websitepilot", "demo", "--output", "outputs/demo"]
