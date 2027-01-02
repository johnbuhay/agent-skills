"""Compile small regular Python files without importing them or echoing source."""

import argparse
import stat
import warnings
from pathlib import Path

LIMIT = 2 * 1024 * 1024


def check(path: Path) -> bool:
    try:
        info = path.lstat()
        if not stat.S_ISREG(info.st_mode) or info.st_size > LIMIT:
            print(f"{path}: expected a regular file of at most 2 MiB")
            return False
        with path.open("rb") as stream:
            data = stream.read(LIMIT + 1)
        if len(data) > LIMIT:
            return False
        with warnings.catch_warnings(record=True) as pending:
            warnings.simplefilter("always")
            compile(data, str(path), "exec", dont_inherit=True)
        for item in pending:
            print(f"{path}:{item.lineno}: {item.category.__name__} during compilation")
        return not pending
    except SyntaxError as error:
        print(f"{path}:{error.lineno or 0}: invalid Python syntax or encoding")
    except (OSError, ValueError, UnicodeError, OverflowError, RecursionError) as error:
        print(f"{path}: compilation failed ({type(error).__name__})")
    return False


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    results = [check(path) for path in parser.parse_args().files]
    return int(not all(results))


if __name__ == "__main__":
    raise SystemExit(main())
