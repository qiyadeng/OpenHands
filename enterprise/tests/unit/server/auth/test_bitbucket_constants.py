import importlib


BITBUCKET_ENV_VARS = (
    'BITBUCKET_DATA_CENTER_CLIENT_ID',
    'BITBUCKET_DATA_CENTER_CLIENT_SECRET',
    'BITBUCKET_DATA_CENTER_HOST',
    'BITBUCKET_SERVER_CLIENT_ID',
    'BITBUCKET_SERVER_CLIENT_SECRET',
    'BITBUCKET_SERVER_HOST',
)


def _reload_constants(monkeypatch):
    for env_var in BITBUCKET_ENV_VARS:
        monkeypatch.delenv(env_var, raising=False)

    import server.auth.constants as constants

    return importlib.reload(constants)


def test_bitbucket_server_env_vars_alias_data_center_vars(monkeypatch):
    constants = _reload_constants(monkeypatch)
    monkeypatch.setenv('BITBUCKET_SERVER_CLIENT_ID', 'server-client-id')
    monkeypatch.setenv('BITBUCKET_SERVER_CLIENT_SECRET', 'server-client-secret')
    monkeypatch.setenv('BITBUCKET_SERVER_HOST', 'bitbucket.company.com')

    constants = importlib.reload(constants)

    assert constants.BITBUCKET_DATA_CENTER_CLIENT_ID == 'server-client-id'
    assert constants.BITBUCKET_DATA_CENTER_CLIENT_SECRET == 'server-client-secret'
    assert constants.BITBUCKET_DATA_CENTER_HOST == 'bitbucket.company.com'
    assert (
        constants.BITBUCKET_DATA_CENTER_TOKEN_URL
        == 'https://bitbucket.company.com/rest/oauth2/latest/token'
    )


def test_bitbucket_data_center_env_vars_take_precedence(monkeypatch):
    constants = _reload_constants(monkeypatch)
    monkeypatch.setenv('BITBUCKET_DATA_CENTER_HOST', 'dc.company.com')
    monkeypatch.setenv('BITBUCKET_SERVER_HOST', 'server.company.com')

    constants = importlib.reload(constants)

    assert constants.BITBUCKET_DATA_CENTER_HOST == 'dc.company.com'
