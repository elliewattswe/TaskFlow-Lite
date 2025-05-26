import argparse
from typing import List

from . import __version__
from .storage import add_task, list_tasks, mark_done


def parse_tags(s: str) -> List[str]:
    return [t.strip() for t in s.split(",") if t.strip()]


def main(argv: List[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="taskflow")
    p.add_argument("--version", action="version", version=__version__)

    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("add", help="add a task")
    a.add_argument("title")
    a.add_argument("--tags", default="")

    l = sub.add_parser("list", help="list tasks")
    l.add_argument("--open", action="store_true")
    l.add_argument("--done", action="store_true")

    d = sub.add_parser("done", help="mark task done")
    d.add_argument("id", type=int)

    args = p.parse_args(argv)

    if args.cmd == "add":
        t = add_task(args.title, parse_tags(args.tags))
        print(f"added #{t.id}: {t.title}")
        return 0

    if args.cmd == "list":
        tasks = list_tasks()
        if args.open and not args.done:
            tasks = [t for t in tasks if not t.is_done()]
        if args.done and not args.open:
            tasks = [t for t in tasks if t.is_done()]
        for t in tasks:
            flag = "✔" if t.is_done() else "·"
            tags = ("[" + ",".join(t.tags) + "]") if t.tags else ""
            print(f"{flag} {t.id:3d}  {t.title} {tags}")
        return 0

    if args.cmd == "done":
        t = mark_done(args.id)
        if not t:
            print("not found")
            return 1
        print(f"done #{t.id}")
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

