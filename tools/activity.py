"""Render the latest 26 weeks of Afham08's public GitHub calendar."""
from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
URL = "https://github.com/users/Afham08/contributions"
COLORS = ["#242e43", "#244f85", "#3184bb", "#df3858", "#ff8995"]


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}

    def handle_starttag(self, tag, attrs):
        cell = dict(attrs)
        if tag == "td" and {"data-date", "data-level"} <= cell.keys():
            day = date.fromisoformat(cell["data-date"])
            level = int(cell["data-level"])
            if not 0 <= level < len(COLORS) or day in self.days:
                raise ValueError("Unexpected contribution cell")
            self.days[day] = level


def render(days):
    last = max(days)
    sunday_offset = (last.weekday() + 1) % 7
    start = last - timedelta(days=175 + sunday_offset)
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="720" height="246" viewBox="0 0 720 246">',
        f'<title>Public contribution levels from {start} to {last}</title>',
        '<style>@media(prefers-reduced-motion:no-preference){.silk{animation:trace 12s linear infinite}@keyframes trace{to{stroke-dashoffset:-96}}}</style>',
        '<rect width="720" height="246" rx="6" fill="#101522"/>',
        '<g font-family="monospace" fill="#eff3fa">',
        '<text x="25" y="36" font-size="22" font-weight="bold">CONTRIBUTION SIGNAL</text>',
        f'<text x="25" y="59" font-size="15">{start:%d %b %Y} — {last:%d %b %Y}</text></g>',
    ]
    for offset in range((last - start).days + 1):
        day = start + timedelta(days=offset)
        level = days[day]  # Reject incomplete calendars before replacing the asset.
        week, weekday = divmod(offset, 7)
        x, y = 25 + 22 * week, 78 + 18 * weekday
        parts.append(f'<rect x="{x}" y="{y}" width="18" height="15" rx="2" fill="{COLORS[level]}"><title>{day} · level {level}</title></rect>')
    parts.extend([
        '<path class="silk" d="M689 0l-45 69v58" fill="none" stroke="#56d4f9" stroke-width="2" stroke-dasharray="20 4"/>',
        '<g transform="translate(644 142)" fill="#ff3955" stroke="#ff3955" stroke-width="3">',
        '<path d="m0-11 7 8-2 15-5 7-5-7-2-15z"/>',
        '<path fill="none" d="m-4-4-13-9-5-16m17 27-20-7-7-12m27 23-19 3-7 13m27-11-12 11-2 17M4-4l13-9 5-16M5-2l20-7 7-12M5 2l19 3 7 13M4 7l12 11 2 17"/></g>',
        '<text x="25" y="227" fill="#cbd7e8" font-family="monospace" font-size="15">LESS</text>',
    ])
    for level, color in enumerate(COLORS):
        parts.append(f'<rect x="{75 + 22 * level}" y="215" width="18" height="14" rx="2" fill="{color}"/>')
    parts.append('<text x="192" y="227" fill="#cbd7e8" font-family="monospace" font-size="15">MORE</text></svg>')
    return "\n".join(parts) + "\n"


if __name__ == "__main__":
    calendar = Calendar()
    with urlopen(Request(URL, headers={"User-Agent": "Earth-08-profile"}), timeout=30) as response:
        calendar.feed(response.read().decode("utf-8"))
    graphic = render(calendar.days)
    output = ROOT / "assets/activity/contributions.svg"
    output.parent.mkdir(exist_ok=True, parents=True)
    pending = output.with_suffix(".tmp")
    pending.write_text(graphic, encoding="utf-8", newline="\n")
    pending.replace(output)
    print(f"Rendered public calendar through {max(calendar.days)}")
