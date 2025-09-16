# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

## Setup

1. Clone the repository
2. Run setup: `make setup`
3. Edit `.env` with your configuration
4. Start the dashboard: `make dashboard`

## Development

- **Install dependencies**: `make install-dev`
- **Run tests**: `make test`
- **Lint code**: `make lint`
- **Format code**: `make format`
- **Clean artifacts**: `make clean`

## Template Updates

If this project was created with cruft, you can update it when the template improves:

```bash
cruft update
```

## Project Structure

```
{{ cookiecutter.project_slug }}/
├── {{ cookiecutter.package_name }}/     # Main package
├── tests/                               # Test files
├── .env.example                         # Environment template
├── pyproject.toml                       # Project configuration
└── Makefile                            # Development commands
```

## Requirements

- Python {{ cookiecutter.python_version }}+
- UV package manager
