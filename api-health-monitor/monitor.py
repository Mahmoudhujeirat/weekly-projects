import argparse
import json
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit

def check(url, timeout=5):
    start = time.monotonic()
    status = None
    try:
        with urlopen(url, timeout=timeout) as response:
            status = response.status
    except HTTPError as exc:
        status = exc.code
        exc.close()
    except (URLError, OSError, ValueError):
        pass
    return {"url": url, "status": status, "ok": status is not None and 200 <= status < 300, "latency_ms": round((time.monotonic()-start)*1000, 2)}

def run(urls, timeout=5):
    with ThreadPoolExecutor(max_workers=5) as pool:
        return list(pool.map(lambda url: check(url, timeout), urls))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="endpoints.json")
    parser.add_argument("--output", default="report.json")
    parser.add_argument("--timeout", type=float, default=5)
    args = parser.parse_args()
    try:
        urls = json.loads(Path(args.config).read_text(encoding="utf-8"))
        if not isinstance(urls, list) or not urls or not all(isinstance(u, str) and urlsplit(u).scheme in ("http", "https") and urlsplit(u).hostname for u in urls) or not 0 < args.timeout <= 120:
            raise ValueError("Expected a nonempty list of HTTP(S) URLs and timeout in (0,120]")
        results = run(urls, args.timeout)
        report = {"timestamp": datetime.now(timezone.utc).isoformat(), "results": results}
        Path(args.output).write_text(json.dumps(report, indent=2), encoding="utf-8")
        for item in results:
            print(item["url"], item["status"], item["latency_ms"], "ms")
        return 0 if all(item["ok"] for item in results) else 1
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

if __name__ == "__main__":
    raise SystemExit(main())
