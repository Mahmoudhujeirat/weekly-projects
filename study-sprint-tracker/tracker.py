import argparse
import json
from pathlib import Path


def load(path):
    return json.loads(path.read_text()) if path.exists() else []


def add(sessions, subject, minutes):
    if not subject.strip() or minutes <= 0:
        raise ValueError('Subject and positive minutes required')
    sessions.append({'subject': subject.strip(), 'minutes': minutes})


def stats(sessions):
    totals = {}
    for session in sessions:
        subject = session['subject']
        totals[subject] = totals.get(subject, 0) + session['minutes']
    return totals


def main():
    parser = argparse.ArgumentParser(description='Track study sessions')
    parser.add_argument('--file', type=Path, default=Path('sessions.json'))
    sub = parser.add_subparsers(dest='command', required=True)
    entry = sub.add_parser('add')
    entry.add_argument('subject')
    entry.add_argument('minutes', type=int)
    sub.add_parser('stats')
    sub.add_parser('list')
    args = parser.parse_args()
    try:
        sessions = load(args.file)
        if args.command == 'add':
            add(sessions, args.subject, args.minutes)
            args.file.write_text(json.dumps(sessions, indent=2))
        elif args.command == 'stats':
            for subject, minutes in sorted(stats(sessions).items()):
                print(f'{subject}: {minutes} min ({minutes / 60:.1f} h)')
        else:
            for session in sessions:
                print(f"{session['subject']}: {session['minutes']} min")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
