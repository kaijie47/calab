import calab


def test_package_importable() -> None:
    assert calab.hello() == "Hello from calab!"
