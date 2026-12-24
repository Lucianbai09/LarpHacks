"""What Vercel loads, both to serve the site and to run the build command in vercel.json."""

import os
import time

from app import create_app

# "Today" for check-ins and day counts. Vercel reserves the TZ setting, so it can't be set in the dashboard.
# This is Toronto time (UTC-5, or UTC-4 from March to November), spelled out so it needs no time zone files.
if "VERCEL" in os.environ:
    os.environ["TZ"] = "EST5EDT,M3.2.0,M11.1.0"
    time.tzset()

app = create_app()
