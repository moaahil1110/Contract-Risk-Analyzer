from types import SimpleNamespace

from kombu.transport.redis import Channel


def test_installed_redis_client_is_accepted_by_celery_transport():
    """kombu raises VersionMismatch here when the installed redis-py is too old.

    The other tests and the E2E job run tasks eagerly, so they never open the
    Redis transport and would not notice an incompatible kombu/redis pair.
    """
    assert Channel._get_client(SimpleNamespace(global_keyprefix="")) is not None
