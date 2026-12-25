.PHONY: install test lint format clean run-examples deploy

install:
	pip install -e ".[dev]"

test:
	pytest tests/ -v --cov=. --cov-report=html

lint:
	flake8 . --exclude=venv,env,.git
	mypy . --ignore-missing-imports

format:
	black .
	isort .

clean:
	find . -type d -name __pycache__ -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	rm -rf .pytest_cache
	rm -rf htmlcov
	rm -rf .coverage
	rm -rf dist
	rm -rf build
	rm -rf *.egg-info

run-examples:
	python examples/document_comparison_example.py
	python examples/multi_agent_example.py
	python examples/transcription_analysis_example.py

deploy:
	python -m azure_ml.deployment

setup-dev:
	pip install -e ".[dev]"
	pip install pytest-cov black flake8 mypy
	@if [ ! -f .env ]; then cp .env.example .env; echo "Created .env from .env.example"; else echo ".env already present"; fi

