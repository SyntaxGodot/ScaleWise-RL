# `cloudrl.logging`

**Layer:** Platform (Phase 1). **Depends on:** `structlog`, `pydantic`.

This module provides the structured logging subsystem for CloudRL.

## Features

- **Structured JSON output:** Ready for Datadog, Loki, or Elasticsearch.
- **Context propagation:** Uses `contextvars` so that `run_id`, `episode_id`, and `step_id` automatically appear on every log line without threading them through function calls.
- **Stdlib bridging:** Third-party libraries that use `import logging` are automatically formatted the same way.
- **Redaction:** Filters out passwords, tokens, and API keys.

## Usage

```python
from cloudrl.logging import configure_logging, get_logger, LoggingConfig
from cloudrl.logging.context import set_run_context

# 1. Configure once at startup
configure_logging(LoggingConfig(format="console", level="INFO"))

# 2. Set context
set_run_context(run_id="exp-123", episode_id=1)

# 3. Log
log = get_logger(__name__)
log.info("Training started", learning_rate=0.001, batch_size=64)