# speclock

**The spec becomes failing checks, and code edits stay blocked until those checks exist.**

Reads check names from a spec. Edits are blocked until every check exists and is recorded as failing.

Python 3.11 or newer. The standard library is the whole dependency list. No API keys.

## Test

```bash
python test_speclock.py
```

## API

`checks_from_spec`, `allow_edit`

## License

MIT
