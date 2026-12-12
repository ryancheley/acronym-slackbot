import pytest


@pytest.fixture(autouse=True)
def _locmem_cache(settings):
    # The database cache would need DB access in every test that makes a request.
    settings.CACHES = {"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}}
