# Jenkins CI/CD Pipeline for a Containerized Notes Application

A historical React/Django learning application with a modernized, deliberately non-production CI/CD workflow using Jenkins, Docker and GitHub Actions.

## Architecture

```mermaid
flowchart LR
    A[GitHub source] --> B[Jenkins / GitHub Actions]
    B --> C[Static checks]
    C --> D[Docker build]
    D --> E[Django system check]
    E -->|Opt-in Jenkins publish| F[Container registry]
    D -. Manual local lab .-> G[Docker Compose]
```

See [architecture and trust boundaries](docs/architecture.md).

## Repository guide

| Component | Purpose |
| --- | --- |
| [Jenkinsfile](Jenkinsfile) | Checkout, validation, image build, smoke check and opt-in delivery |
| [Dockerfile](Dockerfile) | Historical Python 3.9 application image |
| [docker-compose.yml](docker-compose.yml) | Local-only development container on port 8000 |
| [tests/](tests/) | Standard-library offline source and configuration checks |
| [CI workflow](.github/workflows/ci.yml) | Automated repository checks and Docker/Django smoke build |

## Lab validation (no deployment)

```bash
python3 -m unittest discover -s tests -v
docker compose config --quiet
docker build -t notes-app:local .
docker run --rm notes-app:local python manage.py check
```

The Jenkins agent needs Python 3, Docker and checkout access. Publishing is disabled by default; opt in only after reviewing the artifact and configuring a Jenkins-managed registry credential. No automated deployment is configured. For a disposable local demonstration, review the Compose file and invoke it explicitly.

## Known limitations

The application still uses historical dependencies and Django's development server. Runtime compatibility and production security require separate validation. The previously committed SQLite database remains in repository history but is excluded from Docker builds; review its contents and history before redistribution.

The original README referenced [django-notes-app](https://github.com/LondheShubham153/django-notes-app.git). Review upstream attribution and licensing before reuse.

**Status:** learning lab. CI definitions are provided; no production deployment or model/application certification is implied.
