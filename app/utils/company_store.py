import os
import json
import re
from datetime import datetime

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
BASE_PATH = os.path.join(PROJECT_ROOT, "database", "companies")


def slugify(name: str):
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")


def init_company_store(company_name: str):
    slug = slugify(company_name)
    path = os.path.join(BASE_PATH, slug)

    for f in ["google", "news", "jobs", "reviews"]:
        os.makedirs(os.path.join(path, f), exist_ok=True)

    meta = os.path.join(path, "metadata.json")
    if not os.path.exists(meta):
        with open(meta, "w") as f:
            json.dump(
                {
                    "company_name": company_name,
                    "created_at": datetime.utcnow().isoformat()
                },
                f,
                indent=2
            )

    return slug, path
