
import subprocess
import json
from app.utils.logger import log


def _run_node(script_path: str, url: str):
    """Run node script and return parsed JSON or error"""
    try:
        result = subprocess.run(
            ["node", script_path, url],
            capture_output=True,
            text=True,
            timeout=60
        )

        if result.returncode != 0:
            return None, result.stderr.strip()

        if not result.stdout.strip():
            return None, "No output from Node process"

        return json.loads(result.stdout), None

    except Exception as e:
        return None, str(e)


def builtwith_tool(url: str, run_id: str = None):
    """
    MCP BuiltWith tool:
    - Try Wappalyzer
    - Fallback to custom detector
    """

    log("BUILTWITH", f"Running tech detection for {url}", run_id)

    # 1️⃣ Try Wappalyzer
    data, error = _run_node(
        "app/tools/builtwith/detect.js",
        url
    )

    technologies = []

    if data and data.get("technologies"):
        log("BUILTWITH", "Wappalyzer success", run_id)
        technologies = data["technologies"]

    else:
        log(
            "BUILTWITH",
            f"Wappalyzer failed → fallback ({error})",
            run_id
        )

        # 2️⃣ Fallback detector
        data, error = _run_node(
            "app/tools/builtwith/fallback_detect.js",
            url
        )

        if data and data.get("technologies"):
            log("BUILTWITH", "Fallback detector success", run_id)
            technologies = data["technologies"]

    # Normalize output for UI
    normalized = []
    for tech in technologies:
        normalized.append({
            "name": tech.get("name"),
            "category": tech.get("category", "Technology"),
            "confidence": tech.get("confidence", 70),
            "version": tech.get("version"),
            "website": url
        })

    return {
        "results": normalized
    }
