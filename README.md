# TaskFlow Lite

TaskFlow Lite is a tiny personal task tracker CLI. It lets you quickly add tasks, tag them, mark them done, and list them in simple text formats. It’s intentionally minimal so it’s easy to tweak for personal workflows.

This is a solo, hobby project built incrementally. No runtime guarantees; code is written to be readable and hackable.

## Quick peek

```
$ taskflow add "Write blog draft" --tags writing,weekend
$ taskflow list --open
$ taskflow done 3
```

Install for local development

```
$ python -m taskflow.cli list --open
```

## Structure

- `taskflow/__init__.py` – version and shared constants
- `taskflow/storage.py` – file-backed JSONL storage
- `taskflow/model.py` – task dataclass and helpers
- `taskflow/cli.py` – CLI wiring with argparse
- `scripts/` – misc maintenance helpers
- `tests/` – a couple of smoke tests

## Notes

- No external deps.
- Data file lives under `~/.taskflow/tasks.jsonl` by default.
- Tests are lightweight and illustrative; not exhaustive.
