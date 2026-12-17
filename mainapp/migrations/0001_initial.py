from django.db import migrations, models
import django.db.models.deletion


def seed_projects(apps, schema_editor):
    Project = apps.get_model('mainapp', 'Project')
    ProjectImage = apps.get_model('mainapp', 'ProjectImage')
    data = [
        ('Gaurav Rubber Udyog', 'gaurav-rubber-udyog', 'Exhibition stall · Four original on-site views', 'portfolio/covers/gaurav-cover.webp', [
            ('portfolio/gallery/gaurav-rubber-01.webp', 'Corner perspective'),
            ('portfolio/gallery/gaurav-rubber-02.webp', 'Interior and meeting area'),
            ('portfolio/gallery/gaurav-rubber-03.webp', 'Product display wall'),
            ('portfolio/gallery/gaurav-rubber-04.webp', 'Front perspective'),
        ], True, 1),
        ('Rajdhani', 'rajdhani', 'Exhibition stall · On-site photograph', 'portfolio/covers/rajdhani-cover.jpg', [
            ('portfolio/gallery/rajdhani-front.jpg', 'Rajdhani exhibition stall'),
        ], True, 2),
        ('Additional Exhibition Project', 'additional-exhibition-project', 'Completed exhibition project · On-site photograph', 'portfolio/covers/additional-cover.jpg', [
            ('portfolio/gallery/additional-project.jpg', 'Additional exhibition project'),
        ], False, 3),
    ]
    for title, slug, subtitle, cover, photos, featured, order in data:
        project, _ = Project.objects.get_or_create(slug=slug, defaults={
            'title': title, 'subtitle': subtitle, 'cover_image': cover,
            'is_featured': featured, 'is_published': True, 'display_order': order,
        })
        for idx, (path, caption) in enumerate(photos, 1):
            ProjectImage.objects.get_or_create(project=project, image=path, defaults={
                'caption': caption, 'display_order': idx,
            })


def unseed_projects(apps, schema_editor):
    apps.get_model('mainapp', 'Project').objects.filter(slug__in=[
        'gaurav-rubber-udyog', 'rajdhani', 'additional-exhibition-project'
    ]).delete()


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name='Enquiry', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('name', models.CharField(max_length=120)), ('company', models.CharField(blank=True, max_length=150)),
            ('email', models.EmailField(max_length=254)), ('phone', models.CharField(max_length=30)),
            ('event_name', models.CharField(blank=True, max_length=160)), ('stall_size', models.CharField(blank=True, max_length=80)),
            ('message', models.TextField()), ('created_at', models.DateTimeField(auto_now_add=True)),
            ('is_contacted', models.BooleanField(default=False)),
        ], options={'ordering': ['-created_at'], 'verbose_name_plural': 'Enquiries'}),
        migrations.CreateModel(name='Project', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('title', models.CharField(max_length=160)), ('slug', models.SlugField(unique=True)),
            ('subtitle', models.CharField(blank=True, max_length=220)), ('description', models.TextField(blank=True)),
            ('cover_image', models.ImageField(blank=True, null=True, upload_to='portfolio/covers/')),
            ('is_featured', models.BooleanField(default=False)), ('is_published', models.BooleanField(default=True)),
            ('display_order', models.PositiveIntegerField(default=0)), ('created_at', models.DateTimeField(auto_now_add=True)),
        ], options={'ordering': ['display_order', '-created_at']}),
        migrations.CreateModel(name='ProjectImage', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('image', models.ImageField(upload_to='portfolio/gallery/')), ('caption', models.CharField(blank=True, max_length=180)),
            ('display_order', models.PositiveIntegerField(default=0)),
            ('project', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='photos', to='mainapp.project')),
        ], options={'ordering': ['display_order', 'id']}),
        migrations.RunPython(seed_projects, unseed_projects),
    ]
