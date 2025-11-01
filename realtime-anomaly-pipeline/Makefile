.PHONY: dev test fmt lint type build up down
dev:
	python -m pip install --upgrade pip
	pip install -e .[dev]
	pre-commit install
test:
	pytest -q --maxfail=1 --disable-warnings
fmt:
	ruff check --fix .
	black .
	isort .
lint:
	ruff check .
type:
	mypy src
build:
	docker build -t ${IMAGE:-app}:${TAG:-latest} -f docker/Dockerfile .
up:
	docker compose up -d
down:
	docker compose down -v
