set quiet

import? '../sdk-codegen/utils.just'

VENV_NAME := ".venv"
VENV_BIN := if os() == "windows" { VENV_NAME / "Scripts" } else { VENV_NAME / "bin" }

export PATH := `pwd` / VENV_BIN + ":" + env('PATH')

_default:
    just --list --unsorted

# ⭐ run format, lint, typecheck, and tests to prepare for CI
prepare: format lint typecheck test packages-test

# ⭐ run all unit tests
[positional-arguments]
test *args: install-test-deps
    # configured in pyproject.toml
    pytest "$@"

# run a single test by name
test-one test_name: install-test-deps
    # don't use all cores, there's a spin up time to that and we're only using one test
    pytest -k "{{ test_name }}" -n 0

# the separately published companion packages maintained in this repo
PACKAGES := "workload-identity-azure"

# ⭐ test the companion packages in packages/ (all, or just one)
packages-test package="":
    #!/usr/bin/env bash
    set -euo pipefail
    for pkg in {{ if package == "" { PACKAGES } else { package } }}; do
        cd "{{ justfile_directory() }}/packages/$pkg"
        # each package has its own virtualenv and dependencies, so the core
        # `stripe` package never gains them, even transitively
        [ -d .venv ] || python -m venv .venv
        .venv/bin/python -I -m pip install -e ".[test]" --quiet --disable-pip-version-check
        .venv/bin/python -m pytest
    done

# ⭐ check for potential mistakes
lint: install-dev-deps
    python -m flake8 --show-source stripe tests

# verify types using current python version
typecheck: install-test-deps install-dev-deps
    # suppress version update warnings
    PYRIGHT_PYTHON_IGNORE_WARNINGS=1 pyright

# ⭐ format all code
format: install-dev-deps
    ruff format . > /dev/null

# verify formatting, but don't modify files
format-check: install-dev-deps
    ruff format . --check > /dev/null

# remove venv & build artifacts
clean:
    rm -rf {{ VENV_NAME }} venv .tox dist stripe.egg-info

# blow away and reinstall virtual env
reset: clean && venv

# build the package for upload
build: install-build-deps
    rm -rf dist
    python -m build
    python -m twine check dist/*

# typecheck some examples w/ mypy
typecheck-examples: _install-all
    # configured in pyproject.toml
    mypy

# install the tools for local development & static checks
install-dev-deps: (install "dev")

# install everything for unit tests
install-test-deps: (install "test")

# install dependencies to build the package
install-build-deps: (install "build")

_install-all: install-dev-deps install-test-deps install-build-deps

# installs files out of a {group}-requirements.txt into the local venv; mostly used by other recipes
install group: venv
    # always log deps in CI, but don't do it locally
    python -I -m pip install -r deps/{{ group }}-requirements.txt --disable-pip-version-check {{ if env("CI", "") == "true" {""} else if is_dependency() == "true" {"--quiet"} else {""} }}

# create a virtualenv if it doesn't exist; always installs the local package
[private]
venv:
    [ -d {{ VENV_NAME }} ] || ( \
        python -m venv {{ VENV_NAME }} && \
        {{ VENV_BIN }}/python -I -m pip install -e . --quiet --disable-pip-version-check \
    )

# called by tooling
[private]
update-version version:
    echo "{{ version }}" > VERSION
    perl -pi -e 's|VERSION = "[.\d\w]+"|VERSION = "{{ version }}"|' stripe/_version.py
    perl -pi -e 's|^version = "[.\d\w]+"|version = "{{ version }}"|' pyproject.toml


[private]
profile-imports name:
    python -X importtime stripe/main.py 2> {{ name }}.txt
    tuna {{ name }}.txt

[private]
profile name:
    python -m cProfile -o {{ name }}.prof stripe/main.py
    tuna {{ name }}.prof

# ⭐ print the API version this SDK pins and the lowest runtime it supports
print-version-info:
    #!/usr/bin/env bash
    set -euo pipefail
    echo "pinned-api-version: $(rg -N --color never -m1 -o '[0-9]{4}-[0-9]{2}-[0-9]{2}[.\w-]*' stripe/_api_version.py)"
    echo "minimum-runtime-version: $(rg -N --color never -o 'requires-python = ">=([^"]+)"' --replace '$1' pyproject.toml)"
