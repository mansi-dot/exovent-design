from django.db import migrations


def remove_misassigned_additional_project(apps, schema_editor):
    Project = apps.get_model("mainapp", "Project")
    # The only supplied "additional" image is byte-for-byte the Gaurav Rubber
    # photo. Remove this incorrectly labelled project instead of attributing
    # one company's stall to another client.
    Project.objects.filter(slug="additional-exhibition-project").delete()


class Migration(migrations.Migration):
    dependencies = [("mainapp", "0001_initial")]
    operations = [
        migrations.RunPython(remove_misassigned_additional_project, migrations.RunPython.noop),
    ]
