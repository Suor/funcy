Before opening an issue or PR, follow CONTRIBUTING.md. For an overview see README.rst.

## Commands

```bash
pytest -W error                                   # or tests/test_seqs.py::test_take
flake8 funcy && flake8 --select=F,E5,W tests
python type_tests/run.py [mypy|pyright|ty|pyrefly] # checks # E: markers
python type_tests/run.py coverage                 # all public names have type tests
tox -e stubtest                                   # stubs match runtime signatures
cd docs && sphinx-build -b html -W . _build/html
tox -e py313                                      # also lint, docs, typetest
```

## Architecture

All public API is re-exported through `funcy/__init__.py` via wildcard imports. Each module defines `__all__`.

### Key Design Patterns

- **Lazy by default**: Most sequence operations return iterators. Eager variants are prefixed with `l` (e.g., `lmap`, `lfilter`, `lcat`).
- **Extended function protocol** (`funcmakers.py`): Many functions accept not just callables but also regex strings, ints/slices (as `itemgetter`), dicts (as lookup), and sets (as membership test). This is handled by `make_func`/`make_pred`.
- **Type preservation**: Collection operations like `walk` preserve the input type (dict stays dict, set stays set).

### Type Stubs

For type stub details (patterns, `.pyih` code generation, type tests), see [TYPING.md](TYPING.md). For extended `.pyih` syntax reference, see [PYIH.md](PYIH.md).

## Shell Rules

- Never use `cat <<EOF` / heredoc in Bash. Use the Write tool to create files instead, even for temporary ones.

## Code Style

- Max line length: 100
- Flake8 with many relaxed rules (see `tox.ini` `[flake8]` section)
- Tests use the `whatever` library for concise lambda-like expressions (`_ + 1`)
