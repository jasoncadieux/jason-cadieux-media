"""Opening-line rules: "JUST IN:" only on a source released < 6 h before the post goes out (spec G8)."""
import re, datetime as dt
from zoneinfo import ZoneInfo

TZ = ZoneInfo("America/Toronto")
PREFIX = re.compile(r"^\s*JUST IN\s*:\s*", re.I)
MAX_AGE_H = 6


def has_just_in(caption):
    return bool(PREFIX.match(caption or ""))


def source_age_h(released_at, when):
    """Hours between the source release and `when` (both tz-aware or naive ET); None if unknown."""
    if not released_at:
        return None
    r = dt.datetime.fromisoformat(released_at)
    if r.tzinfo is None:
        r = r.replace(tzinfo=TZ)
    if when.tzinfo is None:
        when = when.replace(tzinfo=TZ)
    return (when - r).total_seconds() / 3600


def slot_time(slot_id):
    return dt.datetime.fromisoformat(slot_id).replace(tzinfo=TZ)


def strip_just_in(caption):
    rest = PREFIX.sub("", caption, count=1)
    return rest[:1].upper() + rest[1:]


def fresh(packet, when):
    age = source_age_h(packet.get("released_at"), when)
    return age is not None and 0 <= age < MAX_AGE_H
