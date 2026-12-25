# Sentry CI/CD integration demo

A small, reproducible example of validating a Python service in Docker and GitHub Actions, then checking that Sentry SDK configuration is present before a release workflow proceeds.

> This is a generated portfolio demonstration based on the CI/CD advocacy topics described in the accompanying resume. It is an independent sample, not an official Sentry project and not a claim that these exact files were used in production.

## What it demonstrates

- Containerized Python service with a health endpoint.
- GitHub Actions CI that builds the image and runs tests.
- Sentry SDK initialization from an environment-provided DSN.
- Safe handling of secrets: configure `SENTRY_DSN` as a GitHub Actions secret; never commit credentials.
- A clear separation between test validation and release deployment.

## Run locally

```bash
docker build -t sentry-ci-cd-demo .
docker run --rm -p 8000:8000 -e SENTRY_DSN="" sentry-ci-cd-demo
```

Open `http://localhost:8000/health`.

To enable Sentry, provide a valid DSN through the `SENTRY_DSN` environment variable. The app intentionally runs without telemetry when the variable is unset.

## CI workflow

The workflow in `.github/workflows/ci.yml` builds the container and runs unit tests on pushes and pull requests. It does not publish an image or deploy to an environment.

## Production considerations

Before adapting this example, pin dependencies, configure environment-specific DSNs, review data scrubbing and sampling, and add your organization's release and deployment controls.