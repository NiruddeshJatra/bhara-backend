import pytest


@pytest.fixture(autouse=True)
def _test_settings(settings, tmp_path):
  """Keep uploads out of the real media folder, and skip slow password hashing."""
  settings.MEDIA_ROOT = tmp_path
  settings.PASSWORD_HASHERS = ['django.contrib.auth.hashers.MD5PasswordHasher']


@pytest.fixture
def api_client():
  """Return API client for testing."""
  from django.test import Client
  return Client()
