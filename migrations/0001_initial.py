from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Registration",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("full_name", models.CharField(max_length=120)),
                ("email", models.EmailField(max_length=254)),
                ("phone", models.CharField(max_length=20)),
                ("event", models.CharField(choices=[
                    ("Web Development Workshop", "Web Development Workshop"),
                    ("Tech Conference", "Tech Conference"),
                    ("Design Meetup", "Design Meetup"),
                ], max_length=100)),
                ("registered_at", models.DateTimeField(auto_now_add=True)),
            ],
        ),
    ]
