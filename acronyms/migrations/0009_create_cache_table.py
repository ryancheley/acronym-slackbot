from django.core.management import call_command
from django.db import migrations


def create_cache_table(apps, schema_editor):
    # The database cache (see CACHES) backs django-tripwire's strikes and bans.
    call_command("createcachetable", database=schema_editor.connection.alias)


class Migration(migrations.Migration):
    dependencies = [("acronyms", "0008_alter_acronym_delete_by")]

    operations = [migrations.RunPython(create_cache_table, migrations.RunPython.noop)]
