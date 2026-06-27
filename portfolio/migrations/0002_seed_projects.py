# Generated manually for seeding project data

from django.db import migrations

def seed_projects(apps, schema_editor):
    Project = apps.get_model('portfolio', 'Project')
    
    # 1. E-Commerce Platform
    Project.objects.create(
        title="E-Commerce Platform",
        description="A full-featured e-commerce application with user authentication, product catalog, shopping cart, and mock payment integration.",
        tech_stack="Django SQL Bootstrap",
        image="projects/ecommerce.png",
        github_link="https://github.com/shubhranshusekhar/ecommerce-platform",
        live_link="https://ecommerce-platform-demo.example.com",
    )
    
    # 2. Task Management API
    Project.objects.create(
        title="Task Management API",
        description="A robust REST API for managing tasks and team collaboration, featuring JWT authentication and complex database relationships.",
        tech_stack="Django REST Python",
        image="projects/taskmanager.png",
        github_link="https://github.com/shubhranshusekhar/task-manager-api",
        live_link="https://task-manager-api-demo.example.com",
    )
    
    # 3. Portfolio Dashboard
    Project.objects.create(
        title="Portfolio Dashboard",
        description="An interactive dashboard for visualizing data trends, utilizing modern JavaScript libraries for dynamic charting and data manipulation.",
        tech_stack="JavaScript Chart.js CSS3",
        image="projects/dashboard.png",
        github_link="https://github.com/shubhranshusekhar/portfolio-dashboard",
        live_link="https://portfolio-dashboard-demo.example.com",
    )

def unload_projects(apps, schema_editor):
    Project = apps.get_model('portfolio', 'Project')
    Project.objects.filter(title__in=[
        "E-Commerce Platform",
        "Task Management API",
        "Portfolio Dashboard"
    ]).delete()

class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_projects, unload_projects),
    ]
