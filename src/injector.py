import requests
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

from src.payload import SQL_PAYLOADS
from src.detector import vulnerability_detected
from src.colors import success, warning, error, info


def modify_param(url, param_name, payload):
    parsed = urlparse(url)
    params = parse_qs(parsed.query)
    params[param_name] = payload

    new_query = urlencode(params, doseq=True)
    return urlunparse(parsed._replace(query=new_query))


def scan_url(url):
    info(f"\nStarting SQL Injection Scan...")
    info(f"Target: {url}\n")

    try:
        baseline = requests.get(url, timeout=5)
    except Exception as e:
        error(f"Initial request failed: {e}")
        return

    original_len = len(baseline.text)

    parsed = urlparse(url)
    params = parse_qs(parsed.query)

    if not params:
        warning("No query parameters found — nothing to test.")
        return

    info(f"Parameters detected: {list(params.keys())}\n")

    for param in params:
        print(f"\n--- Testing parameter: {param} ---")

        for payload in SQL_PAYLOADS:
            attack_url = modify_param(url, param, payload)
            print(f"   -> Payload: {payload}")

            try:
                res = requests.get(attack_url, timeout=5)
            except Exception as e:
                error(f"Request failed: {e}")
                continue

            if vulnerability_detected(original_len, res.text):
                error("\n[!!!] SQL Injection vulnerability detected!")
                print(f"Payload URL: {attack_url}\n")
                return

            print("      [-] No indication")

    success("\nScan complete — no vulnerabilities found.")
