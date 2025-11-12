from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from .models import Equipo, Ticket, Stock, UserProfile
import re






class CustomLoginForm(AuthenticationForm):
    username = forms.CharField(
        label='Nombre de usuario o correo',
        widget=forms.TextInput(attrs={
            'class': 'form-control mb-3',
            'placeholder': 'Tu nombre de usuario o correo electrónico'
        })
    )
    password = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control mb-3',
            'placeholder': 'Contraseña'
        })
    )




class CustomRegisterForm(forms.ModelForm):
    first_name = forms.CharField(
        label='Nombre',
        widget=forms.TextInput(attrs={
            'class': 'form-control mb-3',
            'placeholder': 'Nombre'
        })
    )

    last_name = forms.CharField(
        label='Apellidos',
        widget=forms.TextInput(attrs={
            'class': 'form-control mb-3',
            'placeholder': 'Apellidos'
        })
    )

    email = forms.EmailField(
        label='Correo electrónico',
        widget=forms.EmailInput(attrs={
            'class': 'form-control mb-3',
            'placeholder': 'Correo institucional'
        })
    )

    password = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control mb-3',
            'placeholder': 'Contraseña'
        })
    )

    password_confirm = forms.CharField(
        label='Confirmar contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control mb-3',
            'placeholder': 'Confirmar contraseña'
        })
    )



    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']


    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Este correo ya está registrado.")
        return email



    def clean_password(self):
        password = self.cleaned_data.get('password')
        if len(password) < 8:
            raise forms.ValidationError("La contraseña debe tener al menos 8 caracteres.")
        if not re.search(r'[A-Z]', password):
            raise forms.ValidationError("Debe incluir al menos una letra mayúscula.")
        if not re.search(r'[a-z]', password):
            raise forms.ValidationError("Debe incluir al menos una letra minúscula.")
        if not re.search(r'[0-9]', password):
            raise forms.ValidationError("Debe incluir al menos un número.")
        return password


    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm = cleaned_data.get("password_confirm")
        if password and confirm and password != confirm:
            self.add_error('password_confirm', "Las contraseñas no coinciden.")
        return cleaned_data



    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user




class EquipoForm(forms.ModelForm):
    class Meta:
        model = Equipo
        fields = "__all__"
        widgets = {
            "codigo": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej: LAB-001"}),
            "tipo": forms.Select(attrs={"class": "form-select"}),
            "marca": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej: Lenovo"}),
            "modelo": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej: Pavilion 15"}),
            "numero_serie": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej: SN12345"}),
            "procesador": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej: Intel Core i5"}),
            "memoria_ram": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej: 8 GB"}),
            "almacenamiento": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej: 256 GB SSD"}),
            "sistema_operativo": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej: Windows 11 Pro"}),
            "ubicacion": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej: Laboratorio 301, Piso 3"}),
            "responsable": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej: Juan Pérez"}),
            "estado": forms.Select(attrs={"class": "form-select"}),
        }

    def clean(self):
        cleaned_data = super().clean()
        tipo = cleaned_data.get("tipo")
        otro = self.data.get("otro_tipo")
        if tipo == "Otro" and otro:
            cleaned_data["tipo"] = otro
        return cleaned_data



class StockForm(forms.ModelForm):
    class Meta:
        model = Stock
        fields = [
            "nombre",
            "tipo",
            "descripcion",
            "cantidad",
            "stock_minimo",
            "ubicacion",
            "responsable",
        ]
        widgets = {
            "nombre": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre del repuesto"
            }),
            "tipo": forms.Select(attrs={
                "class": "form-select"
            }),
            "descripcion": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Descripción o uso del repuesto",
                "rows": 2
            }),
            "cantidad": forms.NumberInput(attrs={
                "class": "form-control",
                "min": "0"
            }),
            "stock_minimo": forms.NumberInput(attrs={
                "class": "form-control",
                "min": "0"
            }),
            "ubicacion": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ej: Bodega 2, Estante B"
            }),
            "responsable": forms.Select(attrs={
                "class": "form-select"
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["responsable"].queryset = User.objects.filter(is_active=True).order_by("first_name")
        self.fields["responsable"].label_from_instance = lambda obj: f"{obj.first_name} {obj.last_name} ({obj.username})"

    def clean(self):
        cleaned_data = super().clean()
        tipo = cleaned_data.get("tipo")
        otro_tipo = self.data.get("otro_tipo")

        if tipo == "Otro" and not otro_tipo:
            self.add_error("tipo", "Debe especificar el tipo si selecciona 'Otro'.")
        return cleaned_data




class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ["equipo", "problema", "estado", "asignado_a"]
        widgets = {
            "equipo": forms.Select(attrs={
                "class": "form-select",
                "placeholder": "Selecciona un equipo"
            }),
            "problema": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Describe el problema"
            }),
            "estado": forms.Select(attrs={
                "class": "form-select",
                "placeholder": "Selecciona un estado"
            }),
            "asignado_a": forms.Select(attrs={
                "class": "form-select",
                "placeholder": "Selecciona un técnico o encargado"
            }),
        }




class PerfilForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellidos'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Correo electrónico'}),
        }


class PreferenciasForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['receive_notifications', 'dark_mode', 'show_activity']


class EliminarCuentaForm(forms.Form):
    confirmar = forms.BooleanField(required=True, label="Confirmo que deseo eliminar mi cuenta")

