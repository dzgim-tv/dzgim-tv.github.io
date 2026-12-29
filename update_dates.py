import re
from datetime import datetime, timezone, timedelta
from pathlib import Path

now = datetime.now(timezone.utc).replace(microsecond=0)

upload = now.strftime("%Y-%m-%dT%H:%M:%SZ")
start = upload
end = (now + timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ")

dates = {
    "uploadDate": upload,
    "startDate": start,
    "endDate": end
}

for path in Path(".").rglob("*"):
    if path.suffix.lower() not in (".html", ".htm"):
        continue

    try:
        content = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        continue

    if not re.search(r'"@type"\s*:\s*"VideoObject"', content):
        continue

    updated, count = re.subn(
        r'"(uploadDate|startDate|endDate)"\s*:\s*"[^"]*"',
        lambda m: '"' + m.group(1) + '": "' + dates[m.group(1)] + '"',
        content
    )

    if count:
        path.write_text(updated, encoding="utf-8")
        print(f"Updated: {path}")
        print(f"uploadDate: {upload}")
        print(f"startDate: {start}")
        print(f"endDate: {end}")
    else:
        print(f"Dates not found: {path}")
