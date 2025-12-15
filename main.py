import argparse
from src.injector import scan_url

def main():
    parser = argparse.ArgumentParser(
        description="SQL Injection Payload Scanner"
    )

    parser.add_argument(
        "url",
        help="Target URL with parameters (e.g., https://site.com/page.php?id=1)"
    )

    args = parser.parse_args()
    scan_url(args.url)

if __name__ == "__main__":
    main()
