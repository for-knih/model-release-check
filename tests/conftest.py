"""Legacy domain tests explicitly bypass auth; security integration tests opt into enforce."""
import pytest
@pytest.fixture(autouse=True)
def local_domain_regression_environment(monkeypatch):
    monkeypatch.setenv('APP_ENV','test')
    monkeypatch.setenv('SECURITY_MODE','legacy')
