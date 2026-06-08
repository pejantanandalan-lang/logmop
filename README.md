# 🧹 logmop

Log cleaner — scrubs IPs, emails, tokens, and passwords from log files.

## Stack
- **Python** 3.11+
- regex-based scrubber
- supports stdout/stdin piping

## Quick Start
```
pip install -e .
logmop < server.log > clean.log
```
