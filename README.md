# Programming Test

Seven small Python exercises covering string matching, caching, random sampling,
iteration, sequence counting, dates, and database access. The modules are
runnable as scripts or importable for experiments.

## Quick start

Use Python 3.10 or newer. The core exercises and unit tests use the standard
library; the lottery exercise needs IANA time-zone data. If your system does not
provide it (common on Windows), run `python -m pip install tzdata`.

```sh
python fizzbuzz.py
python card_game.py
python -m unittest discover -p '*_test.py' -v
```

| Script | Exercise |
| --- | --- |
| `anagram.py` | Find sorted, unique lowercase anagrams without returning the search word itself. |
| `cache_decorator.py` | Compare `functools.lru_cache` with a single-argument teaching implementation that evicts the least recently used entry. Use the built-in for general-purpose code. |
| `card_game.py` | Shuffle a 52-card deck and deal two five-card hands without replacement. Repeated calls to `deal()` return the same hands. |
| `fizzbuzz.py` | Print 1 through 100, substituting `Fizz`, `Buzz`, or `FizzBuzz` for the matching multiples. |
| `integer_list.py` | Check if a number occurs exactly once in the exercise's sample sequence or a supplied list or tuple. |
| `lotto.py` | Find the next Wednesday or Saturday draw at 20:00 Dublin time. At the cutoff, the answer moves to the following draw. |
| `sql_connector.py` | Create a MySQL demo table, insert with bound parameters, and read rows in ID order. |

`lotto_day()` uses the current time in Dublin. For reproducible results, pass a
`date`, a `YYYY-MM-DD` string (both mean midnight), or a `datetime`. Naive
datetimes are treated as Dublin time; aware datetimes are converted to it.

## Optional MySQL demo

Use a disposable **local** MySQL schema and a non-root demo account with only
`CREATE`, `INSERT`, and `SELECT` on that schema. The schema must already exist.
The script creates the `dedsert_test` table if needed, inserts one example
row each time, prints the table, and closes the connection without dropping it.
Do not point it at a production server or put credentials in source control.
The unit tests mock the driver and never connect to MySQL.

```bash
python -m pip install -r requirements-mysql.txt
export MYSQL_DATABASE=programming_test MYSQL_USER=programming_test
read -rs -p 'MySQL password: ' MYSQL_PASSWORD
export MYSQL_PASSWORD
python sql_connector.py
unset MYSQL_PASSWORD
```

The demo uses `127.0.0.1:3306` by default. Set `MYSQL_HOST` and `MYSQL_PORT`
to override it for a local container or alternate local port.

## Checks

GitHub Actions runs the unit tests on Python 3.10 and 3.14 and checks the source
with Ruff. To run the same lint check locally:

```sh
python -m pip install ruff==0.15.0
python -m ruff check .
```

## Documentation

- Wiki seed (to be published to the GitHub wiki): [wiki/Home.md](wiki/Home.md); once published: https://github.com/sumoward/programming-test/wiki
- Contributing: [CONTRIBUTING.md](CONTRIBUTING.md)
- Security: [SECURITY.md](SECURITY.md)
- Code of conduct: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)

## Licence

MIT — see [LICENSE](LICENSE).
