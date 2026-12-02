from django.contrib.auth import logout
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.shortcuts import redirect
from django.views.decorators.http import require_http_methods


def _split_name(full_name: str):
    parts = (full_name or "").strip().split(None, 1)
    first = parts[0][:150] if parts else ""
    last = parts[1][:150] if len(parts) > 1 else ""
    return first, last


def _normalize_email(value: str) -> str:
    return (value or "").strip().lower()


def _valid_email(value: str) -> bool:
    try:
        validate_email(value)
        return True
    except ValidationError:
        return False


def login_view(request):
    # Public customer login/signup is disabled; browsing and quotes need no account.
    return redirect("home")


def signup_view(request):
    return redirect("home")


@require_http_methods(["POST"])
def logout_view(request):
    logout(request)
    return redirect("home")


def forgot_view(request):
    return redirect("home")


def reset_view(request):
    return redirect("home")
