from django.shortcuts       import redirect
from functools              import wraps

def login_obrigatorio(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):  

        # 🔥 AQUI (debug)
        print("SESSION unidade:", request.session.get("unidade"))

        
        if not request.session.get("unidade"):
            return redirect("login")
        return view_func(request, *args, **kwargs)
    return wrapper