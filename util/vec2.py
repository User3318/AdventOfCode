class Vec2:
	def __init__(self, x: int, y: int):
		self.x = x
		self.y = y

	def sign(self) -> "Vec2":
		sign = lambda x: (x > 0) - (x < 0)
		return Vec2(sign(self.x), sign(self.y))

	def __add__(self, other: "Vec2") -> "Vec2":
		return Vec2(self.x + other.x, self.y + other.y)

	def __sub__(self, other: "Vec2") -> "Vec2":
		return Vec2(self.x - other.x, self.y - other.y)

	def __mul__(self, other: "Vec2|int") -> "Vec2":
		if isinstance(other, int):
			return Vec2(self.x * other, self.y * other)
		return Vec2(self.x * other.x, self.y * other.y)

	def __floordiv__(self, other: "Vec2|int") -> "Vec2":
		if isinstance(other, int):
			return Vec2(self.x // other, self.y // other)
		return Vec2(self.x // other.x, self.y // other.y)

	def __mod__(self, other: "Vec2") -> "Vec2":
		return Vec2(self.x % other.x, self.y % other.y)

	def __eq__(self, other) -> bool:
		return self.x == other.x and self.y == other.y

	def __abs__(self) -> "Vec2":
		return Vec2(abs(self.x), abs(self.y))

	def __hash__(self) -> int:
		return hash((self.x, self.y))

	def __str__(self) -> str:
		return f"({self.x}, {self.y})"

	def __repr__(self) -> str:
		return f"({self.x}, {self.y})"

	def __neg__(self) -> "Vec2":
		return Vec2(-self.x, -self.y)

	def sum_elements(self) -> int:
		return self.x + self.y
