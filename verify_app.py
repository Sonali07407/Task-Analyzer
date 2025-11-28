import os
import django
from django.utils import timezone
from datetime import timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'task_analyzer.settings')
django.setup()

from tasks.models import Task
from django.test import Client

def verify():
    print("Verifying Smart Task Analyzer...")
    
    # Clean up
    Task.objects.all().delete()
    
    # Create Tasks
    now = timezone.now()
    
    t1 = Task.objects.create(
        title="Urgent High Priority",
        priority=3, # High
        due_date=now + timedelta(days=1)
    )
    
    t2 = Task.objects.create(
        title="Low Priority Distant",
        priority=1, # Low
        due_date=now + timedelta(days=10)
    )
    
    t3 = Task.objects.create(
        title="Medium Priority No Date",
        priority=2 # Medium
    )
    
    # Check Scores
    print(f"Task 1 Score: {t1.score:.2f} (Expected > 30)")
    print(f"Task 2 Score: {t2.score:.2f} (Expected ~19)")
    print(f"Task 3 Score: {t3.score:.2f} (Expected 20)")
    
    assert t1.score > t2.score, "High priority urgent task should have higher score"
    assert t1.score > t3.score, "High priority task should beat medium task"
    
    # Check View
    c = Client()
    response = c.get('/')
    print(f"Dashboard Status Code: {response.status_code}")
    assert response.status_code == 200
    
    content = response.content.decode()
    assert "Urgent High Priority" in content
    assert "Low Priority Distant" in content
    
    print("Verification Passed!")

if __name__ == '__main__':
    verify()
