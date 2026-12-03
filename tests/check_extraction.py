"""Manual regression check for the example extraction (not run by pytest).

Fetches the puzzle page of every day that has local example files (throttled,
kept in memory only) and compares the extracted first example of each part
with the local files, which may have been corrected by hand. The previous
heuristic serves as the baseline: a REGRESSION is a part the baseline got
right and the current extraction gets wrong.

  python tests/check_extraction.py [year ...]
"""
import re
import sys
import time

from aoc import data, fetch


def local_example(year: int, day: int, part: int) -> tuple[str, str] | None:
	for suffix in (f"{part}_1", f"{part}"):
		example_input = data.read_text(year, day, f"example_input_{suffix}.txt")
		if example_input:
			return example_input, data.read_text(year, day, f"example_output_{suffix}.txt").strip()
	return None


def baseline_example(article: str, part_1_input: str | None) -> tuple[str, str] | None:
	"""The heuristic before inline examples were supported (incl. the part 2 fallback)."""
	code_blocks = re.findall(r"<pre><code>(.*?)</code></pre>", article, re.S)
	answers = re.findall(r"<code><em>(.*?)</em></code>|<em><code>(.*?)</code></em>", article, re.S)
	example_input = fetch._strip_tags(code_blocks[0]) if code_blocks else part_1_input
	example_output = fetch._strip_tags(next(a for a in answers[-1] if a)) if answers else None
	return (example_input, example_output) if example_input and example_output else None


def extracted(article: str, part: int, part_1_input: str | None,
			  part_1_inline: bool) -> tuple[list[tuple[str, str]], str]:
	"""Mirrors fetch.ensure_examples."""
	examples, style = fetch.extract_examples(article, allow_inline=part == 1 or part_1_inline)
	if not examples and part == 2 and style == "classic" and part_1_input:
		answers = list(fetch._ANSWER.finditer(article))
		if answers and not fetch._PRE.search(article):
			examples = [(part_1_input, fetch._answer_text(answers[-1]))]
	return examples, f"{style}, {len(examples)} example(s)"


def matches(got: list[tuple[str, str]], expected: tuple[str, str]) -> bool:
	"""The local example may be any of the extracted ones."""
	return any(g[0].strip() == expected[0].strip() and g[1] == expected[1] for g in got)


def short(example: tuple[str, str] | None) -> tuple[str, str] | None:
	return None if example is None else (example[0][:40].replace("\n", "\\n"), example[1][:40])


def main(years: list[int]) -> int:
	differences = 0
	for year in years:
		year_dir = data.DATA_DIR / str(year)
		days = sorted(int(d.name[3:]) for d in year_dir.glob("day*")) if year_dir.is_dir() else []
		for day in days:
			expected = {part: local_example(year, day, part) for part in (1, 2)}
			if not any(expected.values()):
				continue
			page = fetch._get_puzzle_page(year, day)
			time.sleep(1)
			if page is None:
				print(f"{year}-{day:02d}: page unavailable")
				continue
			baseline_input_1 = current_input_1 = None
			part_1_inline = False
			for part, article in enumerate(fetch._articles(page)[:2], start=1):
				baseline = baseline_example(article, baseline_input_1)
				got, info = extracted(article, part, current_input_1, part_1_inline)
				if part == 1:
					part_1_inline = info.startswith("inline")
					baseline_input_1 = baseline[0] if baseline else None
					current_input_1 = got[0][0] if got and info.startswith("classic") else None
				if expected[part] is None:
					continue
				ok, baseline_ok = matches(got, expected[part]), matches([baseline] if baseline else [], expected[part])
				label = {(True, True): "ok", (True, False): "IMPROVED", (False, True): "REGRESSION",
						 (False, False): "wrong (as before)"}[ok, baseline_ok]
				print(f"{year}-{day:02d} p{part}: {label} ({info})")
				if not ok:
					print(f"\tgot {short(got[0] if got else None)}\n\tlocal {short(expected[part])}")
				differences += label == "REGRESSION"
	print(f"{differences} regression(s)")
	return 1 if differences else 0


if __name__ == "__main__":
	sys.exit(main([int(y) for y in sys.argv[1:]] or [2024, 2025, 2026]))
