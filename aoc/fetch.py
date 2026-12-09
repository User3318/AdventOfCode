"""Download the puzzle input.

The session token is read from $AOC_SESSION or ~/.config/aoc/session and is
never stored in the repository. Examples are entered by hand (see aoc/runner.py).
"""
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

from aoc.data import data_file, write_text

TOKEN_FILE = Path.home() / ".config" / "aoc" / "session"
USER_AGENT = os.environ.get("AOC_USER_AGENT", "personal-aoc-runner (python urllib)")

_warned_missing_token = False


def get_token() -> str | None:
	token = os.environ.get("AOC_SESSION")
	if not token and TOKEN_FILE.exists():
		token = TOKEN_FILE.read_text()
	return token.strip() if token and token.strip() else None


def _warn_missing_token() -> None:
	global _warned_missing_token
	if not _warned_missing_token:
		print(f"\t[aoc] No session token (set AOC_SESSION or write it to {TOKEN_FILE}); "
			  f"the input has to be added by hand.", file=sys.stderr)
		_warned_missing_token = True


def _download(url: str) -> str | None:
	token = get_token()
	if token is None:
		_warn_missing_token()
		return None
	request = urllib.request.Request(url, headers={"Cookie": f"session={token}", "User-Agent": USER_AGENT})
	try:
		with urllib.request.urlopen(request, timeout=30) as response:
			return response.read().decode()
	except urllib.error.HTTPError as e:
		print(f"\t[aoc] Download of {url} failed: HTTP {e.code}", file=sys.stderr)
	except urllib.error.URLError as e:
		print(f"\t[aoc] Download of {url} failed: {e.reason}", file=sys.stderr)
	return None


def _is_empty(year: int, day: int, name: str) -> bool:
	file = data_file(year, day, name)
	return not file.exists() or file.stat().st_size == 0


def ensure_input(year: int, day: int) -> None:
	if not _is_empty(year, day, "input.txt"):
		return
	text = _download(f"https://adventofcode.com/{year}/day/{day}/input")
	if text:
		write_text(year, day, "input.txt", text)
