"""Value helpers for the Pexels parsers: safe nested access, numbers, text
and ISO dates. Pure functions, no network; every helper tolerates None and
junk.

They mirror seek/shared.py (same names, same semantics); the ones every site
shares come from scraper_utils and the rest live here, because the pexels package
ships as its own open-source repo, which must not pull in other sites'
modules."""
from datetime import datetime
from scraper_utils.values import as_dict, as_list, g, num, to_int_round as to_int
from scraper_utils.text import clean as text
from scraper_utils.dates import iso_date, iso_datetime

# ---- dates ---------------------------------------------------------------------------------

_LONG_DATE_FORMATS = ("%B %d, %Y", "%b %d, %Y", "%d %B %Y", "%d %b %Y", "%Y-%m-%d", "%m/%d/%Y", "%d/%m/%Y")
