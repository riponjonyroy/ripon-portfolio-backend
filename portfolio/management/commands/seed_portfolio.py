"""
Management command to seed Ripon Jony Roy's real portfolio data.
Idempotent — safe to run multiple times via get_or_create.
"""
import datetime
from django.core.management.base import BaseCommand
from portfolio.models import Skill, Experience, Certification


class Command(BaseCommand):
    help = 'Seed Ripon Jony Roy portfolio data: skills, experience, certifications.'

    def handle(self, *args, **options):
        self._seed_skills()
        self._seed_experience()
        self._seed_certifications()
        self.stdout.write(self.style.SUCCESS('Portfolio data seeded successfully.'))

    def _seed_skills(self):
        skills_data = [
            {'name': 'AWS', 'category': 'cloud', 'icon_class': 'fab fa-aws', 'order': 1},
            {'name': 'Azure', 'category': 'cloud', 'icon_class': 'fab fa-microsoft', 'order': 2},
            {'name': 'DevSecOps', 'category': 'devops', 'icon_class': 'fas fa-shield-alt', 'order': 3},
            {'name': 'Terraform', 'category': 'devops', 'icon_class': 'fas fa-code', 'order': 4},
            {'name': 'Azure DevOps', 'category': 'devops', 'icon_class': 'fas fa-infinity', 'order': 5},
            {'name': 'Microsoft 365', 'category': 'cloud', 'icon_class': 'fab fa-microsoft', 'order': 6},
            {'name': 'Docker', 'category': 'devops', 'icon_class': 'fab fa-docker', 'order': 7},
            {'name': 'Kubernetes', 'category': 'devops', 'icon_class': 'fas fa-dharmachakra', 'order': 8},
            {'name': 'Python', 'category': 'programming', 'icon_class': 'fab fa-python', 'order': 9},
            {'name': 'CI/CD', 'category': 'devops', 'icon_class': 'fas fa-sync-alt', 'order': 10},
            {'name': 'ITIL', 'category': 'itsm', 'icon_class': 'fas fa-tasks', 'order': 11},
            {'name': 'CCNA', 'category': 'networking', 'icon_class': 'fas fa-network-wired', 'order': 12},
        ]
        for data in skills_data:
            skill, created = Skill.objects.get_or_create(
                name=data['name'],
                defaults={
                    'category': data['category'],
                    'icon_class': data['icon_class'],
                    'order': data['order'],
                }
            )
            status = 'Created' if created else 'Already exists'
            self.stdout.write(f'  Skill [{status}]: {skill.name}')

    def _seed_experience(self):
        experience_data = [
            {
                'title': 'DevSecOps Engineer',
                'company': 'World Vision International',
                'location': 'Bangladesh',
                'start_date': datetime.date(2022, 1, 1),
                'end_date': None,
                'description': (
                    'Leading DevSecOps practices across cloud infrastructure, integrating security '
                    'into CI/CD pipelines. Managing Azure and AWS environments, implementing '
                    'Infrastructure as Code with Terraform, and overseeing Microsoft 365 and '
                    'Azure DevOps platform governance. Driving cloud security posture management '
                    'and ITSM process improvements across the organisation.'
                ),
                'order': 1,
            },
            {
                'title': 'Senior Cloud Systems Administrator',
                'company': 'World Vision International',
                'location': 'Bangladesh',
                'start_date': datetime.date(2019, 1, 1),
                'end_date': datetime.date(2021, 12, 31),
                'description': (
                    'Administered enterprise cloud systems across Azure and AWS. Managed virtualisation, '
                    'networking (CCNA-level), Microsoft 365 services, and ITSM workflows (ITIL v4). '
                    'Led infrastructure upgrades and disaster recovery planning for critical workloads.'
                ),
                'order': 2,
            },
            {
                'title': 'ICT Coordinator',
                'company': 'World Vision International',
                'location': 'Bangladesh',
                'start_date': datetime.date(2015, 1, 1),
                'end_date': datetime.date(2018, 12, 31),
                'description': (
                    'Coordinated ICT operations for multiple field offices across Bangladesh. '
                    'Provided technical support, managed network infrastructure, and supported '
                    'enterprise applications. Implemented ITSM best practices and ensured '
                    'technology alignment with organisational goals.'
                ),
                'order': 3,
            },
        ]
        for data in experience_data:
            exp, created = Experience.objects.get_or_create(
                title=data['title'],
                company=data['company'],
                defaults={
                    'location': data['location'],
                    'start_date': data['start_date'],
                    'end_date': data['end_date'],
                    'description': data['description'],
                    'order': data['order'],
                }
            )
            status = 'Created' if created else 'Already exists'
            self.stdout.write(f'  Experience [{status}]: {exp.title} at {exp.company}')

    def _seed_certifications(self):
        certs_data = [
            {
                'name': 'AWS Cloud Practitioner',
                'issuer': 'Amazon Web Services',
                'issued_date': datetime.date(2022, 6, 1),
                'credential_url': 'https://aws.amazon.com/certification/certified-cloud-practitioner/',
            },
            {
                'name': 'ITIL v4 Foundation',
                'issuer': 'AXELOS',
                'issued_date': datetime.date(2020, 3, 1),
                'credential_url': 'https://www.axelos.com/certifications/itil-service-management/itil-4-foundation',
            },
            {
                'name': 'CCNA',
                'issuer': 'Cisco',
                'issued_date': datetime.date(2018, 9, 1),
                'credential_url': 'https://www.cisco.com/c/en/us/training-events/training-certifications/certifications/associate/ccna.html',
            },
        ]
        for data in certs_data:
            cert, created = Certification.objects.get_or_create(
                name=data['name'],
                defaults={
                    'issuer': data['issuer'],
                    'issued_date': data['issued_date'],
                    'credential_url': data['credential_url'],
                }
            )
            status = 'Created' if created else 'Already exists'
            self.stdout.write(f'  Certification [{status}]: {cert.name}')
