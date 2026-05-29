# Log Parser

A command-line tool that extracts and displays structured data from log files using regex patterns.

## Overview

This log parser scans a log file for common log components (dates, times, IP addresses, HTTP methods, and URLs) using regular expressions and displays them side by side in a tabular format.

## Features

- **Date extraction** — Finds dates in various formats (e.g., Jan-15-2026, Jan/15/2026)
- **Time extraction** — Captures timestamps (e.g., 10:30:45)
- **IP address extraction** — Identifies IPv4 addresses
- **HTTP method extraction** — Finds HTTP verbs (GET, POST, PUT, DELETE, HEAD, OPTIONS, PATCH)
- **URL extraction** — Extracts websites and URLs
- **Side-by-side display** — Shows all matches aligned in columns for easy comparison

## Usage

```bash
python3 Apache_parser.py <log_file>
```

### Example

```bash
python3 Apache_parser.py log.txt
```

This will output something like:

```
DATE            TIME            IP              METHOD          SITE
Jan-15          10:30:45        192.168.1.1     "GET            https://www.example.com
Jan-16          14:22:13        10.0.0.5        "POST           https://example.org
Jan-17                          172.16.0.1                       https://test.com
```

## Files

- `Apache_parser.py` — Main script that performs the log parsing
- `log.txt` — Sample log file for testing

## Requirements

- Python 3.x
- Built-in `re` and `argparse` modules (no external dependencies)

## How It Works

1. Reads the specified log file
2. Searches for matches using five regex patterns
3. Collects all matches for each pattern type
4. Displays the results in a table with one column per pattern type
5. Aligns matches across rows, using empty cells where a pattern has fewer matches
