from datetime import datetime
from zoneinfo import ZoneInfo
import sys

name = sys.argv[1]
current_time = datetime.now(ZoneInfo("Asia/Kolkata"))

print(f"Hello {name}, right now the time is {current_time.strftime('%a %b %d %I:%M:%S %p %Z %Y')}")
