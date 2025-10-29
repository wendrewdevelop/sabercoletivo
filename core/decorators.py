from django.shortcuts import redirect
from django.urls import reverse
from functools import wraps


def modulo_necessario(modulo_key):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if getattr(request.tenant, modulo_key.lower(), False):
                return view_func(request, *args, **kwargs)
            else:
                return redirect(reverse('core:modulo_desativado'))
        return _wrapped_view
    return decorator