#!/usr/bin/env python3
"""Check whether a list of sites actually respond.

Usage:
    python3 check.py wshun.cloud shunshun.cv
    python3 check.py            # uses the default list below

A single 200 does not mean a site is healthy, so each site is
checked a few times and every result is reported.
"""
import sys
import urllib.error
import urllib.request

DEFAULT_SITES = ["wshun.cloud", "shunshun.cv", "shushun.xyz"]
TRIES = 3
TIMEOUT = 8


def check_once(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "domain-checker/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return str(resp.status)
    except urllib.error.HTTPError as e:
        return str(e.code)
    except Exception as e:  # DNS failure, connection reset, timeout, ...
        return type(e).__name__


def main() -> int:
    sites = sys.argv[1:] or DEFAULT_SITES
    all_ok = True
    for site in sites:
        url = site if site.startswith("http") else f"https://{site}"
        results = [check_once(url) for _ in range(TRIES)]
        ok = all(r.startswith(("2", "3")) for r in results)
        all_ok = all_ok and ok
        print(f"{site:<20} {'OK ' if ok else 'BAD'}  {' / '.join(results)}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
