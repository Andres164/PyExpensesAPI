FROM python:3.14-slim-trixie

WORKDIR /app

ENV PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PORT=8080

CMD ["sh", "-c", "flask db upgrade && gunicorn -w 4 -b 0.0.0.0:$PORT app.run:app"]