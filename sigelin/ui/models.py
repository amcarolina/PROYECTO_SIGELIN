from django.contrib.auth.models import User
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver



class Equipo(models.Model):
    TIPOS = [
        ("Notebook", "Notebook"),
        ("All-in-One", "All-in-One"),
        ("PC de Escritorio", "PC de Escritorio"),
        ("Servidor", "Servidor"),
        ("Impresora", "Impresora"),
        ("Proyector", "Proyector"),
        ("Scanner", "Scanner"),
        ("Monitor", "Monitor"),
        ("Otro", "Otro"),
    ]


    ESTADOS = [
        ("Activo", "Activo"),
        ("En reparación", "En reparación"),
        ("Baja", "Baja"),
        ("Pendiente revisión", "Pendiente revisión"),
    ]


    codigo = models.CharField(max_length=100, unique=True)
    tipo = models.CharField(max_length=50, choices=TIPOS)
    marca = models.CharField(max_length=100, blank=True, null=True)
    modelo = models.CharField(max_length=100, blank=True, null=True)
    numero_serie = models.CharField(max_length=100, blank=True, null=True)
    procesador = models.CharField(max_length=100, blank=True, null=True)
    memoria_ram = models.CharField(max_length=50, blank=True, null=True)
    almacenamiento = models.CharField(max_length=100, blank=True, null=True)
    sistema_operativo = models.CharField(max_length=100, blank=True, null=True)
    ubicacion = models.CharField(max_length=100, blank=True, null=True)
    responsable = models.CharField(max_length=100, blank=True, null=True)
    estado = models.CharField(max_length=50, choices=ESTADOS, default="Activo")
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.codigo} - {self.tipo} ({self.estado})"

    class Meta:
        verbose_name = "Equipo"
        verbose_name_plural = "Equipos"
        ordering = ["codigo"]


class Ticket(models.Model):
    ESTADOS = [
        ('Abierto', 'Abierto'),
        ('Cerrado', 'Cerrado'),
    ]

    equipo = models.ForeignKey(Equipo, on_delete=models.CASCADE, related_name="tickets", db_index=True)
    problema = models.TextField()
    estado = models.CharField(max_length=20, choices=ESTADOS, default='Abierto', db_index=True)
    asignado_a = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="tickets_asignados")
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ticket #{self.id} — {self.equipo.codigo} ({self.estado})"



class Stock(models.Model):
    TIPOS = [
        ("Cable", "Cable"),
        ("Fuente de poder", "Fuente de poder"),
        ("Disco duro", "Disco duro"),
        ("Tarjeta madre", "Tarjeta madre"),
        ("Monitor", "Monitor"),
        ("Teclado", "Teclado"),
        ("Mouse", "Mouse"),
        ("Otro", "Otro"),
    ]

    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=50, choices=TIPOS)
    descripcion = models.TextField(blank=True, null=True)
    cantidad = models.PositiveIntegerField(default=0)
    stock_minimo = models.PositiveIntegerField(default=1)
    ubicacion = models.CharField(max_length=100, blank=True, null=True)
    

    responsable = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="repuestos_asignados",
        verbose_name="Responsable"
    )

    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} ({self.tipo})"

    class Meta:
        verbose_name = "Repuesto"
        verbose_name_plural = "Repuestos"
        ordering = ["nombre"]

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="userprofile")
    receive_notifications = models.BooleanField(default=True)
    dark_mode = models.BooleanField(default=False)
    show_activity = models.BooleanField(default=True)

    def __str__(self):
        return f"Perfil de {self.user.username}"



@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Crea un perfil automáticamente al registrar un nuevo usuario."""
    if created:
        UserProfile.objects.create(user=instance)
