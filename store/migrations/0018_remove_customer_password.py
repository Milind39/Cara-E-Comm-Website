from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('store', '0017_remove_orderitem_size'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='customer',
            name='password',
        ),
    ]
