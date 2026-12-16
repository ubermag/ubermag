import ubermag


def test_version():
    assert isinstance(ubermag.__version__, str)
    assert "." in ubermag.__version__


def test_test_forwards_pytest_args(monkeypatch):
    calls = []

    def run_pytest(args):
        calls.append(args)
        return 5

    monkeypatch.setattr("pytest.main", run_pytest)
    assert ubermag.test() == 5
    assert ubermag.test("-k", "test_version", "--collect-only") == 5
    assert calls[0][:4] == ["-m", "not travis and not docker", "-v", "--pyargs"]
    assert calls[0][-2:] == ["ubermag", "-l"]
    assert calls[1] == [*calls[0], "-k", "test_version", "--collect-only"]
