from django.db import models
from django.db.models import Count
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404

from django import forms
from django.contrib import messages
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.models import User

from .forms import CustomLoginForm, CustomRegisterForm, EquipoForm, TicketForm
from .models import Equipo, Ticket, Stock, UserProfile
from django.contrib.auth import authenticate


def landing(request):
    """Página pública de inicio (landing page)."""
    return render(request, "landing.html")


def support_view(request):
    """Página de soporte/ayuda."""
    return render(request, "support.html")


def login_view(request):
    """Inicio de sesión con username o correo (sin errores por duplicados)."""
    if request.user.is_authenticated:
        return redirect("home")

    form = CustomLoginForm(request, data=request.POST or None)

    if request.method == "POST":
        username_or_email = request.POST.get("username")
        password = request.POST.get("password")

        user = None
        users = User.objects.filter(email=username_or_email)
        if users.exists():
            user = users.first()  
        else:
            
            try:
                user = User.objects.get(username=username_or_email)
            except User.DoesNotExist:
                user = None

        if user:
            user = authenticate(request, username=user.username, password=password)
            if user is not None:
                login(request, user)
                return redirect("home")

        messages.error(request, " Usuario o contraseña incorrectos.")

    return render(request, "login.html", {"form": form})

def generar_username(nombre, apellido):
    base = (nombre[0] + apellido).lower().replace(" ", "")
    username = base
    contador = 1
    while User.objects.filter(username=username).exists():
        username = f"{base}{contador}"
        contador += 1
    return username


def register_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    form = CustomRegisterForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            nombre = form.cleaned_data.get("first_name")
            apellido = form.cleaned_data.get("last_name")
            email = form.cleaned_data.get("email")
            password = form.cleaned_data.get("password")


            base_username = (nombre[0] + apellido).lower().replace(" ", "")
            username = base_username
            contador = 1
            while User.objects.filter(username=username).exists():
                username = f"{base_username}{contador}"
                contador += 1


            user = User.objects.create_user(
                username=username,
                first_name=nombre,
                last_name=apellido,
                email=email,
                password=password,
            )

            messages.success(
                request,
                f" Usuario registrado correctamente.\nTu nombre de usuario es: {username}"
            )
            return redirect("login")
        else:
            messages.error(request, "Por favor corrige los errores en el formulario.")

    return render(request, "register.html", {"form": form})


def logout_view(request):
    """Cerrar sesión."""
    logout(request)
    return redirect("landing")



@login_required
def home(request):
    criticos_equipos = Equipo.objects.filter(estado="En reparación").count()
    tickets_abiertos = Ticket.objects.filter(estado="Abierto").count()
    repuestos_criticos = Stock.objects.filter(cantidad__lt=models.F("stock_minimo")).count()

    return render(request, "home.html", {
        "criticos_equipos": criticos_equipos,
        "tickets_abiertos": tickets_abiertos,
        "repuestos_criticos": repuestos_criticos,
    })


@login_required
def perfil_view(request):
    """Editar datos básicos y contraseña del usuario."""
    user = request.user

    class PerfilForm(forms.ModelForm):
        class Meta:
            model = User
            fields = ["first_name", "last_name", "email"]
            widgets = {
                "first_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Nombre"}),
                "last_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Apellidos"}),
                "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "Correo electrónico"}),
            }

    perfil_form = PerfilForm(request.POST or None, instance=user)
    password_form = PasswordChangeForm(user, request.POST or None)

    if request.method == "POST":
        if "guardar_perfil" in request.POST and perfil_form.is_valid():
            perfil_form.save()
            messages.success(request, "Datos actualizados correctamente.")
            return redirect("perfil")

        if "cambiar_contrasena" in request.POST and password_form.is_valid():
            user = password_form.save()
            update_session_auth_hash(request, user) 
            messages.success(request, "Contraseña actualizada exitosamente.")
            return redirect("perfil")

    return render(
        request,
        "perfil.html",
        {"perfil_form": perfil_form, "password_form": password_form},
    )


@login_required
def toggle_preference(request):
    """
    Actualiza dinámicamente las preferencias del usuario (AJAX).
    Espera POST con:
        - field: nombre del campo en UserProfile
        - value: "true"/"false"
    """
    if request.method == "POST":
        field = request.POST.get("field")
        value = request.POST.get("value") == "true"

        profile, _ = UserProfile.objects.get_or_create(user=request.user)

        
        if field not in {"receive_notifications", "dark_mode", "show_activity"}:
            return JsonResponse({"success": False, "error": "Campo inválido"}, status=400)

        setattr(profile, field, value)
        profile.save()
        return JsonResponse({"success": True})

    return JsonResponse({"success": False}, status=400)


@login_required
def eliminar_cuenta(request):
    """Elimina la cuenta actual (con confirmación desde el form)."""
    if request.method == "POST":
        user = request.user
        logout(request)
        user.delete()
        messages.success(request, "Tu cuenta ha sido eliminada permanentemente.")
        return redirect("landing")
    return redirect("perfil")


@login_required
def equipos_list(request):
    """Listado de equipos con filtros."""
    query = request.GET.get("q", "")
    tipo = request.GET.get("tipo", "")
    estado = request.GET.get("estado", "")

    equipos = Equipo.objects.all().order_by("codigo")

    if query:
        equipos = equipos.filter(models.Q(codigo__icontains=query) | models.Q(ubicacion__icontains=query))
    if tipo:
        equipos = equipos.filter(tipo=tipo)
    if estado:
        equipos = equipos.filter(estado=estado)

    tipos = Equipo.TIPOS
    estados = Equipo.ESTADOS

    return render(
        request,
        "equipos/list.html",
        {"equipos": equipos, "query": query, "tipo": tipo, "estado": estado, "tipos": tipos, "estados": estados},
    )
@login_required
def equipos_detail(request, id):
    equipo = get_object_or_404(Equipo, pk=id)
    return render(request, "equipos/detail.html", {"equipo": equipo})


@login_required
def equipos_form(request, id=None):
    equipo = get_object_or_404(Equipo, pk=id) if id else None

    if request.method == "POST":
        form = EquipoForm(request.POST, instance=equipo)
        if form.is_valid():
            equipo = form.save(commit=False)
            otro_tipo = request.POST.get("otro_tipo")
            if form.cleaned_data.get("tipo") == "Otro" and otro_tipo:
                equipo.tipo = otro_tipo
            equipo.save()
            messages.success(request, "Equipo guardado correctamente.")
            return redirect("equipos_list")
    else:
        form = EquipoForm(instance=equipo)

    return render(request, "equipos/form.html", {"form": form, "edit_mode": bool(id)})


@login_required
def equipos_edit(request, id):
    return equipos_form(request, id=id)


@login_required
def equipos_delete(request, id):
    equipo = get_object_or_404(Equipo, pk=id)
    equipo.delete()
    messages.success(request, f"Equipo {equipo.codigo} eliminado correctamente.")
    return redirect("equipos_list")


@login_required
def tickets_list(request):
    tickets = Ticket.objects.select_related("equipo", "asignado_a").order_by("-fecha_creacion")
    return render(request, "tickets/list.html", {"tickets": tickets})



@login_required
def ticket_detail(request, id):
    ticket = get_object_or_404(Ticket, pk=id)
    return render(request, "tickets/detail.html", {"ticket": ticket})


@login_required
def ticket_form(request, id=None):
    ticket = get_object_or_404(Ticket, pk=id) if id else None

    if request.method == "POST":
        form = TicketForm(request.POST, instance=ticket)
        if form.is_valid():
            form.save()
            messages.success(request, "Ticket guardado correctamente.")
            return redirect("tickets_list")
    else:
        form = TicketForm(instance=ticket)

    return render(request, "tickets/form.html", {"form": form, "edit_mode": bool(id)})


@login_required
def ticket_edit(request, id):
    return ticket_form(request, id=id)


@login_required
def ticket_delete(request, id):
    ticket = get_object_or_404(Ticket, pk=id)
    ticket.delete()
    messages.success(request, f"Ticket #{id} eliminado correctamente.")
    return redirect("tickets_list")




class StockForm(forms.ModelForm):
    class Meta:
        model = Stock
        fields = ["nombre", "tipo", "cantidad", "ubicacion", "stock_minimo"]
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "form-control", "placeholder": "Nombre del repuesto"}),
            "tipo": forms.TextInput(attrs={"class": "form-control", "placeholder": "Tipo"}),
            "cantidad": forms.NumberInput(attrs={"class": "form-control"}),
            "ubicacion": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ubicación"}),
            "stock_minimo": forms.NumberInput(attrs={"class": "form-control"}),
        }


@login_required

def stock_list(request):
    """Inventario de repuestos con búsqueda y filtros."""
    query = request.GET.get("q", "")
    tipo = request.GET.get("tipo", "")
    critico = request.GET.get("critico", "")

    stock = Stock.objects.all().only("nombre", "tipo", "cantidad", "stock_minimo", "ubicacion")


    if query:
        stock = stock.filter(
            models.Q(nombre__icontains=query) |
            models.Q(ubicacion__icontains=query)
        )

    if tipo:
        stock = stock.filter(tipo__icontains=tipo)

    if critico == "1":
        stock = stock.filter(cantidad__lt=models.F("stock_minimo"))

    tipos = Stock.objects.values_list("tipo", flat=True).distinct()

    criticos = stock.filter(cantidad__lt=models.F("stock_minimo"))

    return render(
        request,
        "stock/list.html",
        {
            "stock": stock,
            "tipos": tipos,
            "query": query,
            "tipo": tipo,
            "critico": critico,
            "criticos": criticos,
        },
    )


@login_required
def stock_form(request, id=None):
    repuesto = get_object_or_404(Stock, pk=id) if id else None

    if request.method == "POST":
        form = StockForm(request.POST, instance=repuesto)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Repuesto guardado correctamente.")
            return redirect("stock_list")
        else:
            messages.error(request, "⚠️ Revisa los campos antes de continuar.")
    else:
        form = StockForm(instance=repuesto)

    return render(request, "stock/form.html", {"form": form, "edit_mode": bool(id)})



@login_required
def stock_delete(request, id):
    repuesto = get_object_or_404(Stock, pk=id)
    repuesto.delete()
    messages.success(request, f"Repuesto '{repuesto.nombre}' eliminado correctamente.")
    return redirect("stock_list")


@login_required
def reportes(request):
    equipos_fallados = (
        Ticket.objects.values("equipo")
        .annotate(total_tickets=Count("id"))
        .order_by("-total_tickets")[:5]
    )
    repuestos_usados = Stock.objects.filter(cantidad__gt=0).order_by("cantidad")[:5]

    return render(
        request,
        "reportes/index.html",
        {"equipos_fallados": equipos_fallados, "repuestos_usados": repuestos_usados},
    )
