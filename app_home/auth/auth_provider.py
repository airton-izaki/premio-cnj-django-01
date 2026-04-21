# ────────────────────────────────────────────────────────────
# FUTURO:
# from .api_provider import autenticar as autenticar_impl
# ────────────────────────────────────────────────────────────
from app_home.auth.mock_provider      import Autenticar as autenticar_impl

def autenticar(username, password):
    return autenticar_impl(username, password)