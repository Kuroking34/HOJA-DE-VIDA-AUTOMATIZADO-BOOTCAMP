from django.db import models


class Datospersonales(models.Model):
    idperfil = models.IntegerField(primary_key=True)
    descripcionperfil = models.CharField(max_length=50, blank=True, null=True)
    foto_perfil = models.ImageField(
        upload_to='perfiles/',
        blank=True,
        null=True
    )
    perfilactivo = models.BooleanField(default=False)

    # ➕ control de impresión
    permitir_impresion = models.BooleanField(
        default=False,
        help_text="Permite mostrar el botón de imprimir y los certificados"
    )

    apellidos = models.CharField(max_length=60, blank=True, null=True)
    nombres = models.CharField(max_length=60, blank=True, null=True)
    nacionalidad = models.CharField(max_length=20, blank=True, null=True)
    lugarnacimiento = models.CharField(max_length=60, blank=True, null=True)
    fechanacimiento = models.DateField(blank=True, null=True)
    numerocedula = models.CharField(unique=True, max_length=10, blank=True, null=True)
    sexo = models.CharField(max_length=1, blank=True, null=True)
    estadocivil = models.CharField(max_length=50, blank=True, null=True)
    licenciaconducir = models.CharField(max_length=6, blank=True, null=True)
    telefonoconvencional = models.CharField(max_length=15, blank=True, null=True)
    telefonofijo = models.CharField(max_length=15, blank=True, null=True)
    direcciontrabajo = models.CharField(max_length=50, blank=True, null=True)
    direcciondomiciliaria = models.CharField(max_length=50, blank=True, null=True)
    sitioweb = models.CharField(max_length=60, blank=True, null=True)

    class Meta:
        db_table = 'DATOSPERSONALES'

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        if self.perfilactivo:
            Datospersonales.objects.exclude(pk=self.pk).update(perfilactivo=False)

    def __str__(self):
        return f"{self.nombres} {self.apellidos}"


class Cursosrealizados(models.Model):
    idcursorealizado = models.IntegerField(primary_key=True)
    perfil = models.ForeignKey(
        Datospersonales,
        on_delete=models.CASCADE,
        related_name="cursos",
        blank=True,
        null=True,
        db_column='idperfilconqueestaactivo'
    )
    nombrecurso = models.CharField(max_length=100, blank=True, null=True)
    fechainicio = models.DateField(blank=True, null=True)
    fechafin = models.DateField(blank=True, null=True)
    totalhoras = models.IntegerField(blank=True, null=True)
    descripcioncurso = models.CharField(max_length=100, blank=True, null=True)
    entidadpatrocinadora = models.CharField(max_length=100, blank=True, null=True)
    nombrecontactoauspicia = models.CharField(max_length=100, blank=True, null=True)
    telefonocontactoauspicia = models.CharField(max_length=60, blank=True, null=True)
    emailempresapatrocinadora = models.CharField(max_length=60, blank=True, null=True)
    activarparaqueseveaenfront = models.BooleanField(default=True)

    # existente (NO se toca)
    rutacertificado = models.CharField(max_length=100, blank=True, null=True)

    # ➕ NUEVO PDF
    certificado_pdf = models.FileField(
        upload_to='certificados/cursos/',
        blank=True,
        null=True
    )

    class Meta:
        db_table = 'CURSOSREALIZADOS'


class Experiencialaboral(models.Model):
    idexperiencilaboral = models.IntegerField(primary_key=True)
    perfil = models.ForeignKey(
        Datospersonales,
        on_delete=models.CASCADE,
        related_name="experiencias",
        blank=True,
        null=True,
        db_column='idperfilconqueestaactivo'
    )
    cargodesempenado = models.CharField(max_length=100, blank=True, null=True)
    nombrempresa = models.CharField(max_length=50, blank=True, null=True)
    lugarempresa = models.CharField(max_length=50, blank=True, null=True)
    emailempresa = models.CharField(max_length=100, blank=True, null=True)
    sitiowebempresa = models.CharField(max_length=100, blank=True, null=True)
    nombrecontactoempresarial = models.CharField(max_length=100, blank=True, null=True)
    telefonocontactoempresarial = models.CharField(max_length=60, blank=True, null=True)
    fechainiciogestion = models.DateField(blank=True, null=True)
    fechafingestion = models.DateField(blank=True, null=True)
    descripcionfunciones = models.CharField(max_length=100, blank=True, null=True)
    activarparaqueseveaenfront = models.BooleanField(default=True)

    rutacertificado = models.CharField(max_length=100, blank=True, null=True)

    certificado_pdf = models.FileField(
        upload_to='certificados/experiencia/',
        blank=True,
        null=True
    )

    class Meta:
        db_table = 'EXPERIENCIALABORAL'


class Productosacademicos(models.Model):
    idproductoacademico = models.IntegerField(primary_key=True)
    perfil = models.ForeignKey(
        Datospersonales,
        on_delete=models.CASCADE,
        related_name="productos_academicos",
        blank=True,
        null=True,
        db_column='idperfilconqueestaactivo'
    )
    nombrerecurso = models.CharField(max_length=100, blank=True, null=True)
    clasificador = models.CharField(max_length=100, blank=True, null=True)
    descripcion = models.CharField(max_length=100, blank=True, null=True)
    activarparaqueseveaenfront = models.BooleanField(default=True)

    class Meta:
        db_table = 'PRODUCTOSACADEMICOS'


class Productoslaborales(models.Model):
    idproductoslaborales = models.IntegerField(primary_key=True)
    perfil = models.ForeignKey(
        Datospersonales,
        on_delete=models.CASCADE,
        related_name="productos_laborales",
        blank=True,
        null=True,
        db_column='idperfilconqueestaactivo'
    )
    nombreproducto = models.CharField(max_length=100, blank=True, null=True)
    fechaproducto = models.DateField(blank=True, null=True)
    descripcion = models.CharField(max_length=100, blank=True, null=True)
    activarparaqueseveaenfront = models.BooleanField(default=True)

    class Meta:
        db_table = 'PRODUCTOSLABORALES'


class Reconocimientos(models.Model):
    idreconocimiento = models.IntegerField(primary_key=True)
    perfil = models.ForeignKey(
        Datospersonales,
        on_delete=models.CASCADE,
        related_name="reconocimientos",
        blank=True,
        null=True,
        db_column='idperfilconqueestaactivo'
    )
    tiporeconocimiento = models.CharField(max_length=100, blank=True, null=True)
    fechareconocimiento = models.DateField(blank=True, null=True)
    descripcionreconocimiento = models.CharField(max_length=100, blank=True, null=True)
    entidadpatrocinadora = models.CharField(max_length=100, blank=True, null=True)
    nombrecontactoauspicia = models.CharField(max_length=100, blank=True, null=True)
    telefonocontactoauspicia = models.CharField(max_length=60, blank=True, null=True)
    activarparaqueseveaenfront = models.BooleanField(default=True)

    rutacertificado = models.CharField(max_length=100, blank=True, null=True)

    # ➕ ESTE ES EL CLAVE PARA TU CASO
    certificado_pdf = models.FileField(
        upload_to='certificados/reconocimientos/',
        blank=True,
        null=True
    )

    class Meta:
        db_table = 'RECONOCIMIENTOS'
