from _pytest.python import Metafunc

def pytest_generate_tests(metafunc: Metafunc) -> None:
    metafunc.parametrize("x", list(range(30_000)))
