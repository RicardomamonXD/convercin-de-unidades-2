from tradingbot import __version__


def test_package_version():
    """Basic placeholder test to confirm the package installs correctly."""

    assert isinstance(__version__, str)
    assert __version__
