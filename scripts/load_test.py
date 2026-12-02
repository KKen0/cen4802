
import argparse
import json
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from statistics import mean
from urllib.parse import urlencode
from urllib.request import Request, urlopen

parser = argparse.ArgumentParser(description="Purchase Calculator load test")
parser.add_argument("--url", required=True)
parser.add_argument("--requests", type=int, default=100)
parser.add_argument("--concurrency", type=int, default=10)
parser.add_argument("--output", default="load-test-results.json")
args = parser.parse_args()

if args.requests < 1 or args.concurrency < 1:
    parser.error("Requests and concurrency must be greater than zero")

# Use the same purchase values for every request.
data = urlencode({
    "price": "10",
    "quantity": "2",
    "discount": "10"
}).encode("utf-8")


def send_request(number):
    start = time.perf_counter()

    try:
        request = Request(
            args.url,
            data=data,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            method="POST"
        )

        with urlopen(request, timeout=10) as response:
            status = response.status
            body = response.read().decode("utf-8")
            success = status == 200 and "Final Total: $19.17" in body

        error = "" if success else "Unexpected response"

    except Exception as exc:
        status = None
        success = False
        error = str(exc)

    elapsed_ms = (time.perf_counter() - start) * 1000

    return {
        "request": number,
        "status": status,
        "success": success,
        "response_time_ms": round(elapsed_ms, 2),
        "error": error
    }


print(f"Starting load test: {args.requests} requests")
print(f"Concurrency: {args.concurrency}")

start_time = time.perf_counter()

with ThreadPoolExecutor(max_workers=args.concurrency) as executor:
    results = list(executor.map(send_request, range(1, args.requests + 1)))

total_time = time.perf_counter() - start_time
successful = sum(result["success"] for result in results)
failed = len(results) - successful

times = sorted(result["response_time_ms"] for result in results)
p95_index = max(0, (95 * len(times) + 99) // 100 - 1)

summary = {
    "total_requests": len(results),
    "successful": successful,
    "failed": failed,
    "total_time_seconds": round(total_time, 2),
    "average_response_ms": round(mean(times), 2),
    "p95_response_ms": times[p95_index]
}

Path(args.output).write_text(
    json.dumps({"summary": summary, "results": results}, indent=2),
    encoding="utf-8"
)

print("\nLoad Test Results")
print(f"Total requests: {summary['total_requests']}")
print(f"Successful: {successful}")
print(f"Failed: {failed}")
print(f"Average response: {summary['average_response_ms']} ms")
print(f"P95 response: {summary['p95_response_ms']} ms")
print(f"Total time: {summary['total_time_seconds']} seconds")
print(f"Report saved to: {args.output}")

if failed:
    raise SystemExit(1)
