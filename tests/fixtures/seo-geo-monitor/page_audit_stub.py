"""Stand-in for page_audit.py: reports the title and canonical of a local file."""
import json
import re
import sys
from pathlib import Path

html = Path(sys.argv[1]).read_text(encoding="utf-8")
title = re.search(r"<title>(.*?)</title>", html)
canonical = re.search(r'<link rel="canonical" href="(.*?)"', html)
print(json.dumps({"title": title and title.group(1), "canonical": canonical and canonical.group(1)}))
