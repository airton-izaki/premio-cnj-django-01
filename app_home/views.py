from django.shortcuts import render, redirect
from app_home.auth.auth_provider    import autenticar
from app_home.auth.login_form       import LoginForm
from app_home.utils.auth_utils      import login_obrigatorio

# ────────────────────────────────────────────────────────────────────────────
# Home
# ────────────────────────────────────────────────────────────────────────────
@login_obrigatorio
def HomePage(request):
    return render(request, 'app_home/index.html')
    
# ────────────────────────────────────────────────────────────────────────────
# Tela de login
# ────────────────────────────────────────────────────────────────────────────
def LoginView (request):

    form = LoginForm(request.POST or None)
    
    if request.method == "POST"  and form.is_valid():
        username = form.cleaned_data["username"]
        password = form.cleaned_data["password"]        

        user = autenticar(username, password)

        if user:
            request.session["username"] = user["username"]
            request.session["unidade"] = user["unidade"]

            return redirect ("home")
        
        form.add_error(None, "Usuário ou senha inválidos")
    
    return render(request, "auth/login.html", {"form": form})

# ────────────────────────────────────────────────────────────────────────────
# Sair
# ────────────────────────────────────────────────────────────────────────────
def LogouView (request):
    request.session.flush()
    return redirect('login')