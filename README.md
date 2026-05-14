# All About Me

A small Python package that prints safe local system and user details.

## Install locally

```bash
python3 -m pip install --upgrade build wheel
python3 -m build
python3 -m pip install dist/allaboutme-0.1.0-py3-none-any.whl
```

## Usage

From the project folder:

```bash
./allaboutme
```

Or after installing:

```bash
python3 -c "import allaboutme; allaboutme.allaboutme()"
```

## Importing

```python
import allaboutme
allaboutme.allaboutme()
```

## What it prints

- username, full name, home directory, shell, groups
- hostname, FQDN, MAC address, local IPs
- system and Python version
- CPU count, architecture, memory estimate
- disk usage for `/`
- locale and timezone
- environment summary
- a friendly ASCII art banner at the end

## Publishing

After building with `python3 -m build`, upload to PyPI with:

```bash
python3 -m pip install --upgrade twine
python3 -m twine upload dist/*
```

If you want to test first:

```bash
python3 -m twine upload --repository testpypi dist/*
```
