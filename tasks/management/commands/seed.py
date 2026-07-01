from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from tasks.models import Project, Task
from datetime import date, timedelta
import random


class Command(BaseCommand):
    help = 'Seed TaskFlow with demo data'

    def handle(self, *args, **options):
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin')
            self.stdout.write('Created admin/admin')

        Project.objects.all().delete()

        projects_data = [
            ('Редизайн сайта', 'Полный редизайн корпоративного сайта', '#6366f1'),
            ('Мобильное приложение', 'Разработка iOS/Android приложения', '#10b981'),
            ('CRM интеграция', 'Интеграция с Bitrix24 и AmoCRM', '#f59e0b'),
        ]

        for name, desc, color in projects_data:
            project = Project.objects.create(name=name, description=desc, color=color)

            tasks_data = [
                ('Анализ конкурентов', 'Изучить 5 конкурентов', 'done', 'high', 'Анна'),
                ('Wireframes главной', 'Нарисовать макеты', 'done', 'high', 'Михаил'),
                ('Дизайн UI Kit', 'Компоненты и стили', 'in_progress', 'high', 'Анна'),
                ('Верстка главной', 'HTML/CSS/JS', 'in_progress', 'medium', 'Дмитрий'),
                ('Верстка блога', 'Список статей и детальная', 'todo', 'medium', 'Дмитрий'),
                ('SEO оптимизация', 'Мета-теги, sitemap', 'todo', 'low', 'Ольга'),
                ('Тестирование', 'Кроссбраузерное тестирование', 'review', 'high', 'Михаил'),
                ('Деплой на прод', 'Настройка сервера', 'todo', 'urgent', 'Дмитрий'),
            ]

            for i, (title, desc_t, status, priority, assignee) in enumerate(tasks_data):
                due = date.today() + timedelta(days=random.randint(1, 30))
                Task.objects.create(
                    project=project,
                    title=title,
                    description=desc_t,
                    status=status,
                    priority=priority,
                    assignee=assignee,
                    due_date=due,
                )

        self.stdout.write(self.style.SUCCESS(f'Seeded {Project.objects.count()} projects with tasks'))
