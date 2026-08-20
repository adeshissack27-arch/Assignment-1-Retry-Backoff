import time


def retry_with_backoff(max_retries=3, base_delay=1):
    for attempt in range(max_retries):
        try:
            print(f"Attempt {attempt + 1}")
            
            # Simulate an operation
            if attempt < 2:
                raise Exception("Temporary failure")

            print("Operation successful!")
            return True

        except Exception as error:
            print(f"Failed: {error}")

            if attempt == max_retries - 1:
                print("Maximum retries reached.")
                return False

            delay = base_delay * (2 ** attempt)
            print(f"Retrying in {delay} seconds...")
            time.sleep(delay)


retry_with_backoff()