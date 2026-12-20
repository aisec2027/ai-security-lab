# WAF Log Parser

Counts blocked requests by rule ID from a WAF log file and writes a JSON report.

## How to run

```
python waf_parser.py
```

Reads `waf_sample.log` and writes `report.json` in the same folder.

## Sample output

```json
{
  "source_file": "waf_sample.log",
  "total_blocked": 7,
  "skipped_lines": 2,
  "blocked_by_rule": {
    "942100": 3,
    "941100": 2,
    "913100": 1,
    "930100": 1
  }
}
```

## Notes

- The log data is fake sample data, not from a real system.
- Blank or malformed lines are skipped and counted in `skipped_lines`.

## Limitations

- Assumes a fixed 6-field, space-separated log format (date, time, action, rule ID, source IP, path).
- Real WAF exports (F5, Azure, Cloud Armor) use different formats and would need their own parsers.