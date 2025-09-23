from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin

class UsuarioManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("El usuario debe tener un correo electrónico")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)      # esto llena user.password (hash)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        if extra_fields.get("is_staff") is not True:
            raise ValueError("is_staff=True es obligatorio para superuser")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("is_superuser=True es obligatorio para superuser")
        return self.create_user(email, password, **extra_fields)

class Usuario(AbstractBaseUser, PermissionsMixin):
    id_usuario = models.AutoField(db_column='ID_Usuario', primary_key=True)
    nombre = models.CharField(db_column='Nombre', max_length=80)
    email = models.EmailField(db_column='Email', unique=True, max_length=100)

    # Mapea el password heredado a tu columna 'Contrasenia'
    password = models.CharField(db_column='Contrasenia', max_length=128)

    fecha_nac = models.DateField(db_column='Fecha_nac')
    fecha_registro = models.DateTimeField(db_column='Fecha_registro')
    id_estado = models.ForeignKey('EstadoUsuario', models.DO_NOTHING, db_column='ID_estado')

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UsuarioManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["nombre"]
    EMAIL_FIELD = "email"

    class Meta:
        managed = False
        db_table = 'usuario'



class EstadoUsuario(models.Model):
    id_estado = models.AutoField(db_column='ID_Estado', primary_key=True)
    descripcion = models.CharField(db_column='Descripcion', max_length=140)

    class Meta:
        managed = False
        db_table = 'estado_usuario'



class EstadoPublicacion(models.Model):
    id_estado = models.AutoField(db_column='ID_Estado', primary_key=True)
    descripcion = models.CharField(db_column='Descripcion', max_length=140)

    class Meta:
        managed = False
        db_table = 'estado_publicacion'


class EstadoTransaccion(models.Model):
    id_estado = models.AutoField(db_column='ID_Estado', primary_key=True)
    descripcion = models.CharField(db_column='Descripcion', max_length=140)

    class Meta:
        managed = False
        db_table = 'estado_transaccion'


class Chat(models.Model):
    id_chat = models.AutoField(db_column='ID_Chat', primary_key=True)
    fecha_creacion = models.DateTimeField(db_column='Fecha_creacion')
    id_estado = models.ForeignKey('EstadoPublicacion', models.DO_NOTHING, db_column='ID_Estado')
    id_vendedor = models.ForeignKey('Usuario', models.DO_NOTHING, db_column='ID_Vendedor')
    id_comprador = models.ForeignKey('Usuario', models.DO_NOTHING, db_column='ID_Comprador', related_name='chat_id_comprador_set')
    id_publicacion = models.ForeignKey('Publicacion', models.DO_NOTHING, db_column='ID_Publicacion')

    class Meta:
        managed = False
        db_table = 'chat'


class ImagenMensaje(models.Model):
    id_imagen = models.AutoField(db_column='ID_Imagen', primary_key=True)
    urlimagen = models.CharField(db_column='UrlImagen', max_length=255)
    tipo = models.CharField(db_column='Tipo', max_length=50, blank=True, null=True)
    fecha_subida = models.DateTimeField(db_column='Fecha_subida')
    id_mensaje = models.ForeignKey('Mensaje', models.DO_NOTHING, db_column='ID_Mensaje')

    class Meta:
        managed = False
        db_table = 'imagen_mensaje'


class ImagenPublicacion(models.Model):
    id_imagen = models.AutoField(db_column='ID_Imagen', primary_key=True)
    urlimagen = models.CharField(db_column='UrlImagen', max_length=255)
    tipo = models.CharField(db_column='Tipo', max_length=50, blank=True, null=True)
    fecha_subida = models.DateTimeField(db_column='Fecha_subida')
    id_publicacion = models.ForeignKey('Publicacion', models.DO_NOTHING, db_column='ID_Publicacion')

    class Meta:
        managed = False
        db_table = 'imagen_publicacion'


class Mensaje(models.Model):
    id_mensaje = models.AutoField(db_column='ID_Mensaje', primary_key=True)
    contenido = models.CharField(db_column='Contenido', max_length=300)
    fecha_envio = models.DateTimeField(db_column='Fecha_envio')
    id_usuario_remitente = models.ForeignKey('Usuario', models.DO_NOTHING, db_column='ID_Usuario_Remitente')
    id_chat = models.ForeignKey(Chat, models.DO_NOTHING, db_column='ID_Chat')

    class Meta:
        managed = False
        db_table = 'mensaje'


class Publicacion(models.Model):
    id_publicacion = models.AutoField(db_column='ID_Publicacion', primary_key=True)
    titulo = models.CharField(db_column='Titulo', max_length=40)
    descripcion = models.TextField(db_column='Descripcion', blank=True, null=True)
    precio = models.DecimalField(db_column='Precio', max_digits=10, decimal_places=2)
    fecha_creacion = models.DateTimeField(db_column='Fecha_creacion')
    fecha_cierre = models.DateTimeField(db_column='Fecha_cierre', blank=True, null=True)
    id_usuario_vendedor = models.ForeignKey('Usuario', models.DO_NOTHING, db_column='ID_Usuario_Vendedor')
    id_estado = models.ForeignKey(EstadoPublicacion, models.DO_NOTHING, db_column='ID_Estado')

    class Meta:
        managed = False
        db_table = 'publicacion'


class Reporte(models.Model):
    id_reporte = models.AutoField(db_column='ID_Reporte', primary_key=True)
    descripcion = models.TextField(db_column='Descripcion', blank=True, null=True)
    id_usuario_reporta = models.ForeignKey('Usuario', models.DO_NOTHING, db_column='ID_Usuario_Reporta')
    id_usuario_reportado = models.ForeignKey('Usuario', models.DO_NOTHING, db_column='ID_Usuario_Reportado', related_name='reporte_id_usuario_reportado_set')
    id_chat = models.ForeignKey(Chat, models.DO_NOTHING, db_column='ID_Chat')

    class Meta:
        managed = False
        db_table = 'reporte'


class Transaccion(models.Model):
    id_transaccion = models.AutoField(db_column='ID_Transaccion', primary_key=True)
    monto = models.DecimalField(db_column='Monto', max_digits=10, decimal_places=2)
    metodo_pago = models.CharField(db_column='Metodo_Pago', max_length=50)
    fecha_creacion = models.DateTimeField(db_column='Fecha_creacion')
    fecha_actualizacion = models.DateTimeField(db_column='Fecha_actualizacion', blank=True, null=True)
    id_estado_transaccion = models.ForeignKey(EstadoTransaccion, models.DO_NOTHING, db_column='ID_Estado_transaccion')
    id_chat = models.ForeignKey(Chat, models.DO_NOTHING, db_column='ID_Chat')

    class Meta:
        managed = False
        db_table = 'transaccion'
