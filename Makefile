.PHONY: dev celery

dev:
	DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib:/usr/local/lib uv run uvicorn app.main:app --reload

celery:
	DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib:/usr/local/lib uv run celery -A app.celery_app worker --loglevel=info