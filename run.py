"""
CloudNotes — Application Entry Point

Loads environment variables, creates the Flask application instance using the
application factory, and supports local development execution.
"""

import os
from dotenv import load_dotenv

load_dotenv()

from app import create_app  # noqa: E402

config_name = os.environ.get("FLASK_CONFIG", "development")
app = create_app(config_name)


if __name__ == "__main__":
    is_debug = bool(app.config.get("DEBUG", False))
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=is_debug)
