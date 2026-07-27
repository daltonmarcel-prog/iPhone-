#!/usr/bin/env python3
"""Generate an .ics calendar event file for manual import into the iPhone Calendar app."""
import argparse
import uuid
from datetime import datetime, timedelta, timezone


def parse_datetime(value: str) -> datetime:
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:
        dt = dt.astimezone()
    return dt


def to_ics_datetime(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def to_ics_date(dt: datetime) -> str:
    return dt.strftime("%Y%m%d")


def fold_line(line: str) -> str:
    if len(line) <= 75:
        return line
    parts = [line[:75]]
    rest = line[75:]
    while rest:
        parts.append(" " + rest[:74])
        rest = rest[74:]
    return "\r\n".join(parts)


def escape_text(value: str) -> str:
    return (
        value.replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\n", "\\n")
    )


def build_ics(
    title: str,
    start: datetime,
    end: datetime,
    location: str | None,
    description: str | None,
    all_day: bool,
    alarm_minutes: int | None,
    rrule: str | None,
) -> str:
    now = datetime.now(timezone.utc)
    uid = f"{uuid.uuid4()}@iphone-calendar-events"

    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//iPhone-Calendar-Events//create_event.py//PT",
        "CALSCALE:GREGORIAN",
        "BEGIN:VEVENT",
        f"UID:{uid}",
        f"DTSTAMP:{to_ics_datetime(now)}",
    ]

    if all_day:
        lines.append(f"DTSTART;VALUE=DATE:{to_ics_date(start)}")
        lines.append(f"DTEND;VALUE=DATE:{to_ics_date(end)}")
    else:
        lines.append(f"DTSTART:{to_ics_datetime(start)}")
        lines.append(f"DTEND:{to_ics_datetime(end)}")

    lines.append(f"SUMMARY:{escape_text(title)}")

    if rrule:
        lines.append(f"RRULE:{rrule}")

    if location:
        lines.append(f"LOCATION:{escape_text(location)}")
    if description:
        lines.append(f"DESCRIPTION:{escape_text(description)}")

    if alarm_minutes is not None:
        lines.extend(
            [
                "BEGIN:VALARM",
                "ACTION:DISPLAY",
                f"DESCRIPTION:{escape_text(title)}",
                f"TRIGGER:-PT{alarm_minutes}M",
                "END:VALARM",
            ]
        )

    lines.extend(["END:VEVENT", "END:VCALENDAR"])

    return "\r\n".join(fold_line(line) for line in lines) + "\r\n"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Gera um arquivo .ics para importar manualmente no Calendario do iPhone."
    )
    parser.add_argument("--title", required=True, help="Titulo do evento")
    parser.add_argument(
        "--start",
        required=True,
        help="Data/hora de inicio, ISO 8601 (ex: 2026-07-27T15:00) ou data (ex: 2026-07-27) se --all-day",
    )
    parser.add_argument(
        "--end",
        help="Data/hora de termino, ISO 8601. Se omitido, usa --duration a partir do inicio.",
    )
    parser.add_argument(
        "--duration",
        type=int,
        default=60,
        help="Duracao em minutos, usada se --end nao for informado (padrao: 60)",
    )
    parser.add_argument("--location", help="Local do evento")
    parser.add_argument("--description", help="Descricao/notas do evento")
    parser.add_argument("--all-day", action="store_true", help="Evento de dia inteiro")
    parser.add_argument(
        "--alarm",
        type=int,
        help="Lembrete em minutos antes do evento (ex: 30)",
    )
    parser.add_argument(
        "--rrule",
        help=(
            "Regra de recorrencia no formato RFC 5545, sem o prefixo 'RRULE:' "
            "(ex: 'FREQ=MONTHLY;BYDAY=1FR' para toda primeira sexta-feira do mes)"
        ),
    )
    parser.add_argument(
        "--output",
        default="event.ics",
        help="Caminho do arquivo .ics de saida (padrao: event.ics)",
    )
    args = parser.parse_args()

    if args.all_day:
        start = datetime.fromisoformat(args.start)
        end = datetime.fromisoformat(args.end) if args.end else start + timedelta(days=1)
    else:
        start = parse_datetime(args.start)
        end = parse_datetime(args.end) if args.end else start + timedelta(minutes=args.duration)

    ics_content = build_ics(
        title=args.title,
        start=start,
        end=end,
        location=args.location,
        description=args.description,
        all_day=args.all_day,
        alarm_minutes=args.alarm,
        rrule=args.rrule,
    )

    with open(args.output, "w", newline="") as f:
        f.write(ics_content)

    print(f"Evento criado: {args.output}")


if __name__ == "__main__":
    main()
