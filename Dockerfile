FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements/requirements.txt ./requirements/requirements.txt

RUN pip install --no-cache-dir -r /app/requirements/requirements.txt \
    && pip cache purge

COPY . /app

RUN chmod +x /app/entrypoint.sh

EXPOSE 8000

ENTRYPOINT ["/app/entrypoint.sh"]
