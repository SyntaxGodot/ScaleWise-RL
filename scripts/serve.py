"""Start the inference API.

Usage:
    uv run python scripts/serve.py
"""

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "cloudrl.serving.app:create_app",
        factory=True,
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info",
    )
