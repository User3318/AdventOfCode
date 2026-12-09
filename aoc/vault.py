"""Obfuscated copy of the puzzle data, committed to the repository.

Advent of Code asks not to publish inputs, so data/ is gitignored and every day
is stored as vault/<year>/dayNN.bin instead: all files of data/<year>/dayNN/ as
JSON, zlib-compressed and XOR-encrypted with a SHAKE-256 keystream (HMAC-checked).

The key defaults to a public value so a fresh clone runs without any setup;
this keeps the data out of plain sight on GitHub, it is not real secrecy.
Encryption is deterministic (nonce = hash of the content), so unchanged data
gives identical files and no git diff.
"""
import hashlib
import hmac
import json
import os
import zlib
from pathlib import Path

from aoc.data import ROOT, day_dir

VAULT_DIR = Path(os.environ.get("AOC_VAULT_DIR", ROOT / "vault"))
KEY = os.environ.get("AOC_DATA_KEY", "User3318").encode()
MAGIC = b"AOCV1"
NONCE_SIZE, TAG_SIZE = 16, 32


class VaultError(Exception):
	pass


def vault_file(year: int, day: int) -> Path:
	return VAULT_DIR / str(year) / f"day{day:02d}.bin"


def _xor(data: bytes, nonce: bytes) -> bytes:
	stream = hashlib.shake_256(KEY + nonce).digest(len(data))
	return (int.from_bytes(data, "big") ^ int.from_bytes(stream, "big")).to_bytes(len(data), "big")


def _tag(nonce: bytes, ciphertext: bytes) -> bytes:
	return hmac.new(KEY, MAGIC + nonce + ciphertext, hashlib.sha256).digest()


def encrypt(files: dict[str, str]) -> bytes:
	plain = zlib.compress(json.dumps(files, sort_keys=True).encode(), 9)
	nonce = hashlib.sha256(b"nonce" + plain).digest()[:NONCE_SIZE]
	ciphertext = _xor(plain, nonce)
	return MAGIC + nonce + _tag(nonce, ciphertext) + ciphertext


def decrypt(blob: bytes) -> dict[str, str]:
	if not blob.startswith(MAGIC):
		raise VaultError("not a vault file")
	blob = blob[len(MAGIC):]
	nonce, tag, ciphertext = blob[:NONCE_SIZE], blob[NONCE_SIZE:NONCE_SIZE + TAG_SIZE], blob[NONCE_SIZE + TAG_SIZE:]
	if not hmac.compare_digest(tag, _tag(nonce, ciphertext)):
		raise VaultError("wrong key (AOC_DATA_KEY) or corrupt vault file")
	return json.loads(zlib.decompress(_xor(ciphertext, nonce)))


def read_vault(year: int, day: int) -> dict[str, str]:
	file = vault_file(year, day)
	if not file.exists():
		return {}
	try:
		return decrypt(file.read_bytes())
	except VaultError as e:
		raise VaultError(f"{file}: {e}") from None


def _local_files(year: int, day: int) -> dict[str, str]:
	directory = day_dir(year, day)
	if not directory.is_dir():
		return {}
	return {f.name: f.read_text() for f in sorted(directory.iterdir()) if f.is_file()}


def unpack_day(year: int, day: int) -> None:
	"""Write files from the vault that are missing locally (local files win)."""
	stored = read_vault(year, day)
	if not stored:
		return
	directory = day_dir(year, day)
	for name, text in stored.items():
		file = directory / name
		if not file.exists():
			directory.mkdir(parents=True, exist_ok=True)
			file.write_text(text)


def pack_day(year: int, day: int) -> bool:
	"""Store the local files of a day (merged with the vault) in the vault.
	Returns True if the vault file changed."""
	unpack_day(year, day)
	files = {name: text for name, text in _local_files(year, day).items() if text}
	if not files:
		return False
	blob = encrypt(files)
	file = vault_file(year, day)
	if file.exists() and file.read_bytes() == blob:
		return False
	file.parent.mkdir(parents=True, exist_ok=True)
	file.write_bytes(blob)
	return True


def stored_days() -> list[tuple[int, int]]:
	return sorted((int(f.parent.name), int(f.stem[3:])) for f in VAULT_DIR.glob("[0-9]*/day[0-9][0-9].bin"))
