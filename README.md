# Jenkins CI/CD Pipeline for a Containerized Notes Application

A hands-on DevOps lab demonstrating how a React/Django notes application can move from source control through a Jenkins pipeline to a Docker container. The repository preserves its original application code and pipeline configuration for learning and review.

## Architecture

```mermaid
flowchart LR
    A[GitHub source] --> B[Jenkins agent]
    B --> C[Docker build]
    C --> D[Container registry]
    D --> E[Docker Compose host]
    E --> F[Notes application]
```

This is the intended pipeline flow, not a claim of a currently working deployment.

## Repository guide

| Component | Purpose |
| --- | --- |
| [Jenkinsfile](Jenkinsfile) | Checkout, image build, registry push and Compose deployment stages |
| [Dockerfile](Dockerfile) | Python 3.9-based container image for the Django application |
| [docker-compose.yml](docker-compose.yml) | Example container deployment on port 8000 |
| [api/](api/) and [notesapp/](notesapp/) | Application source |
| [requirements.txt](requirements.txt) | Historical Python package versions |

## Review the lab

Use an isolated development environment with Git, Docker and, for the pipeline, a Jenkins agent with Docker access. Review the Dockerfile and dependencies before building. To examine the intended local build without publishing it:

```bash
docker build -t notes-app:local .
```

The Dockerfile starts Django's development server; it is not a production server configuration.

## Engineering considerations

- The pipeline builds one image name but references a different name in the tag/push stage. Align the image names before running it.
- Compose currently references a pre-existing image; update the registry reference to match a verified build before a deployment.
- Review credentials handling with Jenkins-managed credentials; never commit registry passwords or tokens.
- Review the committed SQLite database for sensitive data and avoid packaging it into a distributable image.
- Refresh the historical dependencies and base image, test the application, and introduce a validated production serving configuration before any deployment.

## Status and attribution

**Historical learning lab — deployment and tests have not been verified in this documentation update.** The earlier README referenced the [django-notes-app project](https://github.com/LondheShubham153/django-notes-app.git). Review upstream attribution and licensing before reuse or redistribution.
