"""Download the puzzle input and extract the examples from the puzzle page.

The session token is read from $AOC_SESSION or ~/.config/aoc/session and is
never stored in the repository. Only input.txt and the extracted example files
are written; the puzzle page itself is kept in memory and never saved. Existing
non-empty files are never overwritten, so hand-corrected examples stay as they are.
"""
import html
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

from aoc.data import data_file, write_text

TOKEN_FILE = Path.home() / ".config" / "aoc" / "session"
USER_AGENT = os.environ.get("AOC_USER_AGENT", "personal-aoc-runner (python urllib)")

_warned_missing_token = False
_puzzle_pages: dict[tuple[int, int], str | None] = {}


def get_token() -> str | None:
	token = os.environ.get("AOC_SESSION")
	if not token and TOKEN_FILE.exists():
		token = TOKEN_FILE.read_text()
	return token.strip() if token and token.strip() else None


def _warn_missing_token() -> None:
	global _warned_missing_token
	if not _warned_missing_token:
		print(f"\t[aoc] No session token (set AOC_SESSION or write it to {TOKEN_FILE}); "
			  f"input and examples have to be added by hand.", file=sys.stderr)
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


def _articles(page: str) -> list[str]:
	return re.findall(r'<article class="day-desc">(.*?)</article>', page, re.S)


def _get_puzzle_page(year: int, day: int) -> str | None:
	"""Puzzle page, requested at most once per run and not written to disk."""
	if (year, day) not in _puzzle_pages:
		_puzzle_pages[year, day] = _download(f"https://adventofcode.com/{year}/day/{day}")
	return _puzzle_pages[year, day]


def _strip_tags(text: str) -> str:
	return html.unescape(re.sub(r"<[^>]+>", "", text))


def extract_example(article: str) -> tuple[str | None, str | None]:
	"""Heuristic: the example input is the first <pre><code> block, the expected
	example answer is the last highlighted <code><em>…</em></code> of the part."""
	code_blocks = re.findall(r"<pre><code>(.*?)</code></pre>", article, re.S)
	answers = re.findall(r"<code><em>(.*?)</em></code>|<em><code>(.*?)</code></em>", article, re.S)
	example_input = _strip_tags(code_blocks[0]) if code_blocks else None
	example_output = _strip_tags(next(a for a in answers[-1] if a)) if answers else None
	return example_input, example_output


def ensure_examples(year: int, day: int) -> None:
	missing = [part for part in (1, 2)
			   if _is_empty(year, day, f"example_input_{part}.txt") or _is_empty(year, day, f"example_output_{part}.txt")]
	if not missing:
		return
	page = _get_puzzle_page(year, day)
	if page is None:
		return
	example_input_1 = None
	# part 2 only appears on the page once part 1 is solved
	for part, article in enumerate(_articles(page)[:2], start=1):
		example_input, example_output = extract_example(article)
		if part == 1:
			example_input_1 = example_input
		elif example_input is None:
			example_input = example_input_1  # part 2 usually reuses the example of part 1
		if part not in missing:
			continue
		if example_input and _is_empty(year, day, f"example_input_{part}.txt"):
			write_text(year, day, f"example_input_{part}.txt", example_input)
		if example_output and _is_empty(year, day, f"example_output_{part}.txt"):
			write_text(year, day, f"example_output_{part}.txt", example_output)
