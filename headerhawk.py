import argparse
from utils.banner import show_banner
from utils.validator import validate_target
from analyzer.scanner import Scanner
from analyzer.headers import HeaderAnalyzer
from analyzer.scorer import ScoreEngine
from reports.html_report import generate_html_report
from rich import print


def scan_target(url):
    try:
        url = validate_target(url)

        scanner = Scanner(url)
        scanner.send_request()

        data = scanner.get_all_data()

        analyzer = HeaderAnalyzer(data["headers"])
        results = analyzer.run_all_checks()

        score_engine = ScoreEngine(results)
        report = score_engine.report()

        html_file = generate_html_report(data, report)

        print(f"\n[+] Target: {url}")
        print(f"[+] Score: {report['score']}/100")
        print(f"[+] Grade: {report['grade']}")
        print(f"[+] Report saved: {html_file}")

        return {
            "url": url,
            "data": data,
            "report": report
        }

    except Exception as e:
        print(f"[ERROR] {url} -> {e}")
        return None


def batch_scan(file_path):
    results = []

    try:
        with open(file_path, "r") as f:
            targets = [line.strip() for line in f if line.strip()]

        print(f"\n[+] Loaded {len(targets)} targets\n")

        for target in targets:
            result = scan_target(target)
            if result:
                results.append(result)

        print("\n[+] Batch Scan Completed")
        print(f"[+] Successful scans: {len(results)}")

    except FileNotFoundError:
        print("[ERROR] File not found")


def main():
    show_banner()

    parser = argparse.ArgumentParser(description="HeaderHawk Security Scanner")

    parser.add_argument("-u", "--url", help="Single target URL")
    parser.add_argument("-f", "--file", help="File with list of domains")

    args = parser.parse_args()

    if args.file:
        batch_scan(args.file)

    elif args.url:
        scan_target(args.url)

    else:
        print("[ERROR] Provide -u or -f option")


if __name__ == "__main__":
    main()
