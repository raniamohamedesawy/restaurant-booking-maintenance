FROM python:3.10-slim
ENV PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN sed -i 's/^psycopg2==/psycopg2-binary==/' requirements.txt && pip install --no-cache-dir -r requirements.txt
COPY . .
# DEF-13 (M3): generate staticfiles manifest inside the image. The app uses
# whitenoise CompressedManifestStaticFilesStorage; without this, `{% static %}`
# raises `Missing staticfiles manifest entry ...` and 2 profile tests error in
# the container. `staticfiles/` is gitignored (not copied), so build it here.
# SECRET_KEY has a safe build-time fallback ("dev-insecure-key"); collectstatic
# does not query the database; set real SECRET_KEY at runtime for production.
RUN python manage.py collectstatic --noinput
EXPOSE 8000
CMD ["sh", "-c", "python manage.py migrate && python manage.py runserver 0.0.0.0:8000"]
