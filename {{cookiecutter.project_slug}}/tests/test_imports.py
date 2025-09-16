"""Smoke test for absolute imports."""


def test_absolute_imports_work():
    """Test that all modules can be imported using absolute imports."""
    # These should not raise ImportError
    from {{ cookiecutter.package_name }} import __version__
    from {{ cookiecutter.package_name }}.config import config
    from {{ cookiecutter.package_name }}.logger import logger
    
    # Basic assertions to ensure imports worked
    assert __version__ is not None
    assert config is not None
    assert logger is not None


def test_dashboard_imports():
    """Test that dashboard module imports work."""
    # This should not raise ImportError
    import {{ cookiecutter.package_name }}.dashboard
    
    assert {{ cookiecutter.package_name }}.dashboard is not None
