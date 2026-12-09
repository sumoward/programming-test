"""Calculate the next Wednesday or Saturday draw at 20:00 Dublin time."""

from datetime import datetime, time, timedelta
from zoneinfo import ZoneInfo

DUBLIN = ZoneInfo('Europe/Dublin')
DRAW_WEEKDAYS = (2, 5)
DRAW_TIME = time(20)


def lotto_day(chosen_day=None):
    """Return the date of the first draw strictly after the supplied time.

    Interpret dates and YYYY-MM-DD strings as midnight in Dublin, and naive
    datetimes as local Dublin time. With no argument, use the current time.
    """
    if chosen_day is None:
        local = datetime.now(DUBLIN)
    elif isinstance(chosen_day, datetime):
        if chosen_day.utcoffset() is None:
            local = chosen_day.replace(tzinfo=DUBLIN)
        else:
            local = chosen_day.astimezone(DUBLIN)
    else:
        if isinstance(chosen_day, str):
            chosen_day = datetime.strptime(chosen_day, '%Y-%m-%d').date()
        local = datetime.combine(chosen_day, time.min, tzinfo=DUBLIN)

    day = local.date()
    if local.time() >= DRAW_TIME:
        day += timedelta(days=1)
    days_until_draw = min((weekday - day.weekday()) % 7 for weekday in DRAW_WEEKDAYS)
    return day + timedelta(days=days_until_draw)


if __name__ == '__main__':
    print(lotto_day())
