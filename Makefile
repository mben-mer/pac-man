CONFIG ?= config.json
MYPY_FLAGS = --warn-return-any --warn-unused-ignores --ignore-missing-imports \
             --disallow-untyped-defs --check-untyped-defs
# système de la machine qui construit le paquet (darwin, linux...)
OS := $(shell uname -s | tr '[:upper:]' '[:lower:]')

.PHONY: install run debug clean lint lint-strict package

install:
	uv sync

run:
	uv run python pac-man.py $(CONFIG)

debug:
	uv run python -m pdb pac-man.py $(CONFIG)

clean:
	find . -type d -name "__pycache__" -not -path "./.venv/*" -exec rm -rf {} +
	rm -rf .mypy_cache .pytest_cache build dist

lint:
	uv run flake8 .
	uv run mypy . $(MYPY_FLAGS)

lint-strict:
	uv run flake8 .
	uv run mypy . --strict

package:
	uv run pyinstaller --noconfirm pacman.spec
	cp config.json HOW_TO_PLAY.txt dist/
	cd dist && rm -f pacman-$(OS).zip && \
		zip pacman-$(OS).zip pacman config.json HOW_TO_PLAY.txt
