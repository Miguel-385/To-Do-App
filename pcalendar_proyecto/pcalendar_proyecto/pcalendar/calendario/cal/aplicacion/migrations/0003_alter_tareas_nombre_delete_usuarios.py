from django.conf import settings
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('aplicacion', '0002_remove_tareas_estado_alter_tareas_estado_nombre_and_more'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        # Primero las tareas pasan a apuntar al User de Django...
        migrations.AlterField(
            model_name='tareas',
            name='nombre',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='tareas', to=settings.AUTH_USER_MODEL),
        ),
        # ...y luego ya se puede borrar la tabla Usuarios antigua
        migrations.DeleteModel(
            name='Usuarios',
        ),
    ]
