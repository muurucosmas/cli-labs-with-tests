import argparse

parser = argparse.ArgumentParser(description='Tracking projects')

subparsers = parser.add_subparsers()

add_user = subparsers.add_parser('add_user')
add_user.add_argument('username',help='Name of the user')

list_project = subparsers.add_parser('list_project')
list_project.add_argument('list-projects')

complete_task = subparsers.add_parser('complete-task')

complete_task.add_argument('task_id',type=int,help='Task ID')
args = parser.parse_args()
