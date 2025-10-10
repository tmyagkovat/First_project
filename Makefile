install:
	uv sync
brain-games:
	uv run VD-games
build:
	uv build
package-install:
	uv tool install dist/*whl
