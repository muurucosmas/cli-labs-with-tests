class project:
  def __init__(self,title,description,due_date):
    self.title = title
    self.description = description
    self.due_date = due_date

  def __str__(self):
    return f'Title {self.title} description {self.description} due_date {self.due_date}'