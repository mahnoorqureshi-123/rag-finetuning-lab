# RAG Document Processing Application

[![Python CI](https://github.com/mahnoorqureshi-123/rag-finetuning-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/mahnoorqureshi-123/rag-finetuning-lab/actions/workflows/ci.yml)

## Project Description

This Python-based RAG application loads text documents, divides their content into smaller chunks, and displays the processed results.

## Features

- Load TXT documents.
- Validate document paths and file extensions.
- Handle document loading errors.
- Split document text into chunks.
- Display total documents and generated chunks.
- Automated testing and code quality checks.

## Technologies Used

- Python
- Pytest and Pytest-cov
- Ruff
- Git and GitHub
- Docker
- GitHub Actions

## Project Setup

Clone the repository:

    git clone https://github.com/mahnoorqureshi-123/rag-finetuning-lab.git
    cd rag-finetuning-lab

Install dependencies:

    python -m pip install -r requirements.txt

## Run Application

    python rag_app.py

## Testing

Run tests:

    python -m pytest -v

Run coverage:

    python -m pytest --cov=rag_app --cov-report=term-missing

Run Ruff:

    python -m ruff check .

Local verification:
- 12 automated tests passed.
- Code coverage: 72.22%.
- Ruff checks passed.

## Docker

Build image:

    docker build -t rag-finetuning-lab .

Run container:

    docker run --rm rag-finetuning-lab

## Continuous Integration

Workflow: `.github/workflows/ci.yml`

- Python 3.12 and 3.13 testing.
- Ruff checks.
- Pytest testing.
- Minimum 70% coverage.
- Coverage artifact upload.

## Continuous Delivery

Workflow: `.github/workflows/cd.yml`

- Automated tests.
- Docker image build and GHCR publishing.
- Commit SHA image tagging.
- Staging smoke test.
- Production environment verification.

Note: Production job verifies and runs the container image; it does not deploy to an external server.

## Rollback

Workflow: `.github/workflows/rollback.yml`

1. Open GitHub Actions.
2. Select Manual Docker Rollback.
3. Click Run workflow.
4. Enter a previous working image tag.
5. Run the workflow to verify and execute that image.

## Security Review

Files:
- `insecure_ai_workflow.yml`
- `secure_ai_workflow.yml`

Security improvements include restricted permissions, safer pull request triggers, avoiding unsafe shell interpolation, and protecting secrets.

## AI Assistance Log

The `ai_log.md` file documents five AI-assisted project activities.
