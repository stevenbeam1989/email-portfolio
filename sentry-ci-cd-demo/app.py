import os

from flask import Flask, jsonify

app = Flask(__name__)

dsn = os.getenv("SENTRY_DSN", "").strip()
if dsn:
    import sentry_sdk
    from sentry_sdk.integrations.flask import FlaskIntegration

    sentry_sdk.init(
        dsn=dsn,
        integrations=[FlaskIntegration()],
        traces_sample_rate=float(os.getenv("SENTRY_TRACES_SAMPLE_RATE", "0")),
        send_default_pii=False,
    )


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/debug/error")
def debug_error():
    # Deliberate test endpoint; do not expose this route in production.
    raise RuntimeError("Example error for validating Sentry instrumentation")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
