import random
import time


def call_api():
    """Simulasi API call yang kadang gagal."""
    if random.random() < 0.7:
        raise ConnectionError("API unavailable")

    return {"status": "success", "data": {"order_id": 123}}


def fetch_with_retry(max_attempts=5, delay_seconds=1):
    attempts = 0

    while attempts < max_attempts:
        attempts += 1

        try:
            response = call_api()
            print(f"Attempt {attempts}: success")
            return response
        except ConnectionError as error:
            print(f"Attempt {attempts}: failed - {error}")

            if attempts < max_attempts:
                time.sleep(delay_seconds)

    raise RuntimeError("API failed after maximum retry attempts")


if __name__ == "__main__":
    result = fetch_with_retry()
    print(result)