import json
from django.core.management.base import BaseCommand
from core.models import Project, Experience, Skill


class Command(BaseCommand):
    help = 'Seed the database with initial portfolio data'

    def handle(self, *args, **options):
        if Project.objects.exists():
            self.stdout.write('Data already seeded. Skipping.')
            return

        Project.objects.bulk_create([
            Project(
                name='BNI Internal Portal',
                type_display='Banking · Frontend',
                type_key='frontend',
                description='Built and maintained a feature-rich internal web portal for Bank BNI, covering employee workflows, reporting dashboards, and document management. Focused on React performance, accessibility, and seamless REST API integration.',
                emoji='🏦',
                gradient_from='#b8d8f5',
                gradient_to='#6FB3FF',
                tags=json.dumps(['React', 'TypeScript', 'REST API', 'Ant Design']),
                order=1,
            ),
            Project(
                name='Odoo ERP Customization',
                type_display='Enterprise · ERP',
                type_key='erp',
                description='Delivered end-to-end Odoo ERP customisations for manufacturing and retail clients — covering module development, data migration, business process analysis, and post-go-live support.',
                emoji='⚙️',
                gradient_from='#a8eae5',
                gradient_to='#4ED0C7',
                tags=json.dumps(['Python', 'Odoo', 'PostgreSQL', 'XML']),
                order=2,
            ),
            Project(
                name='Healthcare System API',
                type_display='Health-Tech · Backend',
                type_key='backend',
                description='Designed and built a HIPAA-compliant RESTful API for a telemedicine platform, covering patient records, appointment scheduling, and e-prescription workflows with JWT auth and OpenAPI documentation.',
                emoji='🩺',
                gradient_from='#c8e8ff',
                gradient_to='#7FDBFF',
                tags=json.dumps(['C#', 'ASP.NET Core', 'SQL Server', 'Docker']),
                order=3,
            ),
        ])

        Experience.objects.bulk_create([
            Experience(
                role='Frontend Engineer',
                company='Bank BNI',
                year_range='2022 – Present',
                description='Building and maintaining internal web applications for one of Indonesia\'s largest state-owned banks. Leading React frontend development, REST API integration, and CI/CD pipeline management on Azure DevOps.',
                order=1,
            ),
            Experience(
                role='Full-stack Developer',
                company='Various Clients',
                year_range='2020 – 2022',
                description='Delivered full-stack web solutions for SME clients across manufacturing, retail, and services. Stack covered React/TypeScript frontends, Python/Django and C#/ASP.NET Core backends, Odoo ERP customisations, and cloud deployment.',
                order=2,
            ),
            Experience(
                role='PM Bootcamp Graduate',
                company='Purwadhika',
                year_range='2024',
                description='Completed an intensive Product Management bootcamp covering user research, product discovery, roadmap planning, sprint facilitation, and stakeholder communication. Applied PM frameworks to real-world case studies.',
                order=3,
            ),
        ])

        Skill.objects.bulk_create([
            Skill(
                category='Frontend',
                icon='🎨',
                items=json.dumps(['TypeScript', 'React', 'Next.js', 'JavaScript', 'Tailwind CSS']),
                order=1,
            ),
            Skill(
                category='Backend',
                icon='⚙️',
                items=json.dumps(['C#', 'ASP.NET Core', 'Python', 'Django', 'Odoo ERP']),
                order=2,
            ),
            Skill(
                category='Database',
                icon='🗄️',
                items=json.dumps(['PostgreSQL', 'SQL Server', 'Oracle', 'Redis']),
                order=3,
            ),
            Skill(
                category='Product',
                icon='📋',
                items=json.dumps(['User Research', 'Roadmapping', 'Agile / Scrum', 'Figma', 'Stakeholder Mgmt']),
                order=4,
            ),
        ])

        self.stdout.write(self.style.SUCCESS('Successfully seeded portfolio data.'))
