FROM python:3.13-alpine

RUN apk upgrade --no-cache \
    && adduser -D appuser

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
    && pip uninstall -y pip \
    && rm -rf /usr/local/lib/python3.13/ensurepip

COPY --chown=appuser:appuser app.py .
USER appuser

EXPOSE 5000
CMD ["python", "app.py"]
