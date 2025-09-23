from django.http import JsonResponse
from django.utils import timezone
from django.contrib.auth.hashers import make_password
from django.db import IntegrityError
from .models import Usuario, EstadoUsuario
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import LoginForm
from .services.eco_news import fetch_eco_news
from django.utils.http import url_has_allowed_host_and_scheme

def home(request):
    noticias = fetch_eco_news(limit=6)   # 6 últimas noticias
    return render(request, "core/home.html", {"noticias": noticias})


def login_view(request):
    form = LoginForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        email = form.cleaned_data["email"]
        password = form.cleaned_data["password"]

        user = authenticate(request, email=email, password=password)
        if user is not None:
            if not user.is_active:
                messages.error(request, "Tu cuenta está desactivada.")
            else:
                login(request, user)
                # Intentar redirigir a 'next' si viene y es seguro
                nxt = request.GET.get("next") or request.POST.get("next")
                if nxt and url_has_allowed_host_and_scheme(nxt, allowed_hosts={request.get_host()}):
                    return redirect(nxt)
                return redirect("home")
        else:
            messages.error(request, "Correo o contraseña incorrectos")

    return render(request, "core/login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("login")

def register(request):
    if request.method == "GET":
        return render(request, "core/register.html")

    # POST: puede venir desde fetch (AJAX) o un form normal
    name = request.POST.get("name")
    email = request.POST.get("email")
    password = request.POST.get("password")
    birthdate = request.POST.get("birthdate")  # 'YYYY-MM-DD'

    # validaciones mínimas en servidor
    if not name or not email or not password or not birthdate:
        return JsonResponse({"error": "Faltan campos obligatorios."}, status=400)

    try:
        estado = EstadoUsuario.objects.get(pk=1)
    except EstadoUsuario.DoesNotExist:
        return JsonResponse({"error": "Estado por defecto no configurado."}, status=500)

    try:
        # Creamos el usuario SIN pasar contrasenia
        usuario = Usuario(
            nombre=name,
            email=email,
            fecha_nac=birthdate,
            fecha_registro=timezone.now(),
            id_estado=estado,
            is_active=True
        )
        # Guardar la contraseña en el campo correcto
        usuario.set_password(password)
        usuario.save()

        return JsonResponse({"success": True, "id": usuario.id_usuario}, status=201)

    except IntegrityError:
        return JsonResponse({"error": "El correo ya está registrado."}, status=400)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

def publicaciones(request):
    return render(request,"core/publicaciones.html")
