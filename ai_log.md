AI LOG ENTRY 1: GITHUB ACTIONS SECURITY REVIEW

AI Tool: ChatGPT

Task:
Review an insecure GitHub Actions workflow and create a secure version.

Security Issues Identified:
1. Dangerous pull_request_target trigger.
2. Excessive write-all permissions.
3. Unpinned checkout action using @main.
4. Unsafe execution of untrusted pull request code.
5. Command injection through pull request title.
6. Exposure of GitHub token in logs.
7. Unpinned dependencies.

Improvements:
1. Replaced pull_request_target with pull_request.
2. Restricted permissions to contents: read.
3. Used versioned GitHub Actions.
4. Removed unsafe shell interpolation.
5. Removed secret printing.
6. Specified Python version.
7. Added Ruff and pytest checks.

Outcome:
Created insecure_ai_workflow.yml for security analysis and secure_ai_workflow.yml as the corrected example.







AI LOG ENTRY 2: DOCKERFILE AND CONTAINERIZATION

AI Tool: ChatGPT

Task:
Create and review a Dockerfile for the RAG application.

AI Assistance:
Reviewed the Dockerfile structure and helped identify that the Python application needed a main execution guard.

Changes:
Added Dockerfile using python:3.12-slim.
Copied rag_app.py and docs into the container.
Added the main execution guard to rag_app.py.

Outcome:
Docker image built successfully and the container processed the HR policy document correctly.


AI LOG ENTRY 3: CI/CD PIPELINE DESIGN

AI Tool: ChatGPT

Task:
Design a GitHub Actions CD workflow.

AI Assistance:
Helped create a workflow with testing, Docker image building, GHCR publishing, staging smoke testing, and production approval.

Changes:
Created .github/workflows/cd.yml.
Added commit SHA image tagging.
Added staging and production jobs.

Outcome:
CD workflow was added to the repository and merged through Pull Request #9.


AI LOG ENTRY 4: DOCKER ROLLBACK WORKFLOW

AI Tool: ChatGPT

Task:
Create a manual rollback workflow for Docker images.

AI Assistance:
Helped design a workflow_dispatch process that accepts a previous image tag.

Changes:
Created .github/workflows/rollback.yml.
Added Docker image pull and rollback container verification steps.

Outcome:
Manual rollback workflow was added to the repository.

Note:
The workflow verifies and runs the selected previous image; it does not configure an external server deployment.


AI LOG ENTRY 5: TESTING AND FINAL PROJECT REVIEW

AI Tool: ChatGPT

Task:
Review project testing, code quality, Docker build, and GitHub workflow configuration.

AI Assistance:
Helped interpret Ruff, Pytest, Docker build, and GitHub Actions results.

Verification:
Ruff checks passed.
All 12 pytest tests passed locally.
Code coverage was previously measured at 72.22%.
Docker image built successfully.
Docker container processed the sample HR policy document.

Outcome:
The project was reviewed and the CD workflow was merged into the main branch.
