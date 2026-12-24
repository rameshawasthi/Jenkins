# CI/CD architecture and trust boundaries

```mermaid
flowchart LR
    S[GitHub source] --> J[Jenkins checkout]
    S --> G[GitHub Actions CI]
    J --> V[Offline source checks]
    G --> V
    V --> B[Isolated Docker image build]
    B --> T[Django system check]
    T -->|Opt-in only in Jenkins| R[Docker Hub]
    B -. Manual local build .-> L[Loopback-only Compose lab]
```

- Jenkins uses the checked-out repository rather than a hard-coded URL.
- The same local image tag is built and smoke-checked.
- Publishing requires an explicit pipeline parameter and a Jenkins-managed credential. The credential is consumed through standard input rather than a command argument; temporary Docker configuration is removed.
- GitHub Actions does not publish, deploy or use registry credentials.
- Compose is a local development example and binds only to the local interface.
- The original Python 3.9 base image, application, SQLite file and historical dependency pins are retained. The Docker build context excludes the database and local environment files. Review the original Git history and dependencies before distributing the image or treating the project as production software.

## Validation

```bash
python3 -m unittest discover -s tests -v
docker compose config --quiet
docker build -t notes-app:local .
docker run --rm notes-app:local python manage.py check
```

Use a disposable lab and review third-party licensing. The static tests do not prove application behavior, dependency security or deployment readiness.
