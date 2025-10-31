.PHONY: lint
lint:
	uv run ruff check VD_games

.PHONY: format
format:
	uv run ruff format VD_games
	uv run ruff check --fix VD_games

.PHONY: install
install:
	uv sync

.PHONY: build
build:
	uv build

.PHONY: test
test:
	uv run vd-even

.PHONY: clean
clean:
	rm -rf dist/ build/ *.egg-info/

.PHONY: all
all: install lint build test
