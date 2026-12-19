class Task:
  def __init__(self,title,status,assigned_to):
    self.title =title
    self.status = status
    self.assigned_to = assigned_to
  def __str__(self):
    return f'Title {self.title} status {self.status} assigned to {self.assigned_to}'
  
      
