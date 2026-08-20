# Retry/Backoff Assignment

## Project Overview

This project demonstrates a retry and exponential backoff mechanism in Python.

The program retries an operation when a temporary failure occurs. The waiting time increases after each failed attempt.

## How It Works

The program:

1. Attempts to perform an operation.
2. Detects a temporary failure.
3. Waits before trying again.
4. Increases the waiting time after each failure.
5. Stops when the operation succeeds or the maximum number of retries is reached.

## Retry Configuration

- Maximum retries: 3
- Initial delay: 1 second
- Backoff strategy: Exponential backoff

The delay follows this pattern:

- Attempt 1 → wait 1 second
- Attempt 2 → wait 2 seconds
- Attempt 3 → success

## Testing

The program was tested in the VS Code terminal using:

```text
The program was tested in the VS Code terminal using:

```text
python retry_backoff.py
```

### Test Result

```text
Attempt 1
Failed: Temporary failure
Retrying in 1 seconds...
Attempt 2
Failed: Temporary failure
Retrying in 2 seconds...
Attempt 3
Operation successful!
```