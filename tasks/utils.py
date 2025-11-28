from django.utils import timezone
from datetime import timedelta

def calculate_task_score(task):
    """
    Calculates the priority score of a task.
    Score = (Priority Weight * 10) + (100 / (Days Until Due + 1))
    
    Priority Weights:
    - High (3): 30 points base
    - Medium (2): 20 points base
    - Low (1): 10 points base
    
    Urgency Bonus:
    - Due today: ~100 points
    - Due tomorrow: ~50 points
    - Due in 10 days: ~9 points
    """
    
    # Priority Weight
    priority_map = {
        3: 30, # High
        2: 20, # Medium
        1: 10, # Low
    }
    base_score = priority_map.get(task.priority, 10)
    
    # Urgency Score
    if task.due_date:
        now = timezone.now()
        time_diff = task.due_date - now
        days_until_due = max(0, time_diff.days)
        
        # Avoid division by zero and cap urgency
        urgency_score = 100 / (days_until_due + 1)
    else:
        urgency_score = 0
        
    return base_score + urgency_score
