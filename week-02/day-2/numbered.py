tasks = ["Write tests", "Fix the bug", "Push the branch"]

# Print:
#   1. Write tests
#   2. Fix the bug
#   3. Push the branch
#
# Numbering starts at 1.


 
tasks = ["Write tests", "Fix the bug", "Push the branch"]
for i, tasks in enumerate(tasks, start=1):
  print(f"{i},  {tasks}")
