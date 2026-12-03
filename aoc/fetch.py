"""Download the puzzle input and extract the examples from the puzzle page.

The session token is read from $AOC_SESSION or ~/.config/aoc/session and is
never stored in the repository. Only input.txt and the extracted example files
are written; the puzzle page itself is kept in memory and never saved. Existing
non-empty files are never overwritten, so hand-corrected examples stay as they are.
Examples the heuristic gets wrong belong in the committed override/ directory
(see aoc/data.py).
"""
import html
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

from aoc.data import data_file, example_names, has_override, write_text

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


_ANSWER = re.compile(r"<code><em>(.*?)</em></code>|<em><code>(.*?)</code></em>", re.S)
_PRE = re.compile(r"<pre><code>(.*?)</code></pre>", re.S)
_NEXT_PRE = re.compile(r"\s*<pre><code>(.*?)</code></pre>", re.S)
_INLINE_CODE = re.compile(r"<code>(.*?)</code>", re.S)


def _answer_text(match: re.Match) -> str:
	return _strip_tags(match.group(1) if match.group(1) is not None else match.group(2))


def _is_truncated(text: str) -> bool:
	"""Single line cut off with an ellipsis, e.g. "abcabcabc..." (grids may end in dots)."""
	text = text.strip()
	return "\n" not in text and (text.endswith("…") or re.search(r"[^.]\.\.\.$", text) is not None)


def _looks_like_illustration(text: str) -> bool:
	"""A <pre> block that is cut off or annotates something with marker lines like "   ^ here"."""
	return _is_truncated(text) or any(re.fullmatch(r"\s*\^+\s+\w.*", line) for line in text.splitlines())


def _classic_example(article: str) -> tuple[str, str] | None:
	"""The first <pre><code> block, answered by the last highlighted answer of the part."""
	blocks = _PRE.findall(article)
	answers = list(_ANSWER.finditer(article))
	if not blocks or not answers:
		return None
	return _strip_tags(blocks[0]), _answer_text(answers[-1])


def _inline_examples(article: str) -> list[tuple[str, str]]:
	"""Examples given inline: every highlighted answer is paired with the first
	non-trivial inline <code> since the previous answer. Segments containing a
	<pre> block are skipped, there the inline code is usually not the input."""
	examples = []
	segment_start = 0
	for answer in _ANSWER.finditer(article):
		segment = article[segment_start:answer.start()]
		segment_start = answer.end()
		if "<pre>" in segment:
			continue
		for code in _INLINE_CODE.findall(segment):
			if "<em>" in code:
				continue
			text = _strip_tags(code)
			if len(text.strip()) >= 3 and not re.fullmatch(r"[\d\s,.+-]+", text) and not _is_truncated(text):
				examples.append((text, _answer_text(answer)))
				break
	return examples


def _blocks_announced_by(article: str, answer: re.Match) -> list[str] | None:
	"""The <pre><code> blocks introduced by the paragraph holding the answer,
	e.g. "This map contains <code><em>5</em></code> squares:" followed by the map.
	None if the sentence holding the answer doesn't end with ':' right before a <pre>,
	or if a block highlights parts of itself (an annotated illustration)."""
	pre = _PRE.search(article, answer.end())
	if pre is None:
		return None
	gap = article[answer.end():pre.start()]
	if _ANSWER.search(gap) or "<p>" in gap:
		return None
	# answer and colon in the same sentence ("... score of 7036. Here's a path:" doesn't count)
	rest = _strip_tags(gap).rstrip()
	if not rest.endswith(":") or re.search(r"[.!?]\s", rest):
		return None
	blocks = []
	while pre is not None:
		if "<em>" in pre.group(1):
			return None
		blocks.append(_strip_tags(pre.group(1)))
		pre = _NEXT_PRE.match(article, pre.end())
	return blocks


def _labelled_examples(article: str) -> list[tuple[str, str]]:
	"""Examples whose answer is stated in the sentence announcing them. Only used
	when there are at least two answers and every one announces a block: classic
	puzzles state an answer after the example, even if a final answer like
	"takes 22 steps:" is followed by an illustration."""
	answers = list(_ANSWER.finditer(article))
	announced = [_blocks_announced_by(article, answer) for answer in answers]
	if len(answers) < 2 or any(blocks is None for blocks in announced):
		return []
	return [(block, _answer_text(answer)) for answer, blocks in zip(answers, announced)
			for block in blocks if not _looks_like_illustration(block)]


def extract_examples(article: str, allow_inline: bool = True) -> tuple[list[tuple[str, str]], str]:
	"""Returns the (input, answer) pairs of a part and their style:
	"classic", "inline" or "labelled".

	Classic puzzles show one example input as the first <pre><code> block and
	end with its answer. Some puzzles instead give several short inputs inline,
	each followed by its answer; this is assumed when there is no usable <pre>
	block (none, or only an illustration) and at least two inline pairs exist.
	Others announce each <pre> block with its answer ("This map contains 5
	squares:"), see _labelled_examples.
	Part 2 of a classic puzzle often has no <pre> block and walks through the
	part 1 example step by step, so callers pass allow_inline=False there."""
	labelled = _labelled_examples(article)
	if labelled:
		return labelled, "labelled"
	classic = _classic_example(article)
	inline = _inline_examples(article) if allow_inline else []
	if len(inline) >= 2 and (classic is None or _looks_like_illustration(classic[0])):
		return inline, "inline"
	if classic is not None and _looks_like_illustration(classic[0]):
		return [], "classic"
	return ([classic] if classic else []), "classic"


def _missing_examples(year: int, day: int, part: int) -> bool:
	if has_override(year, day, part):
		return False
	return any(_is_empty(year, day, name) for name in example_names(part, 1))


def ensure_examples(year: int, day: int) -> None:
	missing = [part for part in (1, 2) if _missing_examples(year, day, part)]
	if not missing:
		return
	page = _get_puzzle_page(year, day)
	if page is None:
		return
	classic_input_1 = None
	part_1_inline = False
	# part 2 only appears on the page once part 1 is solved
	for part, article in enumerate(_articles(page)[:2], start=1):
		# a day sticks to one style: inline examples in part 2 only after inline examples in part 1
		examples, style = extract_examples(article, allow_inline=part == 1 or part_1_inline)
		if part == 1:
			part_1_inline = style == "inline"
			if style == "classic" and examples:
				classic_input_1 = examples[0][0]
		elif style == "classic" and classic_input_1 is not None:
			# part 2 usually reuses the example of part 1, only stating a new answer
			answers = list(_ANSWER.finditer(article))
			if not _PRE.search(article) and answers:
				examples = [(classic_input_1, _answer_text(answers[-1]))]
		if part not in missing:
			continue
		for n, (example_input, example_output) in enumerate(examples, start=1):
			input_name, output_name = example_names(part, n)
			if _is_empty(year, day, input_name):
				write_text(year, day, input_name, example_input)
			if _is_empty(year, day, output_name):
				write_text(year, day, output_name, example_output)
