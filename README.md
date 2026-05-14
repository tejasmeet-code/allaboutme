# All About Me

A small Python utility that prints safe local system and user details.

## Usage

From the project folder:

```bash
/usr/local/bin/python3 extra.py
```

or:

```bash
./allaboutme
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

## Publish online

To make this library available online:

1. Put the code in a GitHub repo.
2. Add a `pyproject.toml` or `setup.py`.
3. Tag a release and publish to PyPI.

A minimal `pyproject.toml` is included for packaging.
