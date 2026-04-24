import datetime

# Define the list of assignments with due date and importance (1 = Low, 3 = High)
# list of dictionaries: {"subject": "", "title": "", "due_date": "yyyy-mm-dd", "importance": (int 1-3)}
assignments = [
    {"subject": "JPN", "title": "fill out sheet (recurring)", "due_date": "2026-04-25", "importance": 1},
    {"subject": "JPN", "title": "chapter 1 kanji review", "due_date": "2026-04-25", "importance": 1},
    {"subject": "JPN", "title": "worksheet a + b", "due_date": "2026-04-27", "importance": 2},
    {"subject": "JPN", "title": "WB p45-46 (bottom of 45 dont do)", "due_date": "2026-04-27", "importance": 2},
]

# Get the current date
today = datetime.datetime.today().date()

# Function to return color based on importance and due date
def get_color(due_date, importance):
    days_left = (due_date - today).days
    
    # Assign colors based on days left and importance
    ret = ""
    if days_left < 2:  # Due soon
        if importance >= 3:
            ret = "#D92E2E" # bright red
        elif importance == 2:
            ret = "#FC5F4B" # salmonish
        else:
            ret = "#FF9F38" # orange
        return ret
    elif days_left < 5:  # Coming up
        if importance >= 3:
            ret = "#FFCB46" # yellow orange
        elif importance == 2:
            ret = "#F7E457" # yellow
        else:
            ret = "#E9ECDA" # beige
        return ret
    else:  # Not urgent yet
        if importance >= 3:
            ret = "#01903D" # forest green
        elif importance == 2:
            ret = "#57B741" # green
        else:
            ret = "#A9E155" # yellow green
        return ret

# Add a sorting key for the assignments, based on urgency and importance
def sort_key(assignment):
    due_date = datetime.datetime.strptime(assignment["due_date"], "%Y-%m-%d").date()
    days_left = (due_date - today).days
    # Sort by days left (sooner first), and then by importance (higher importance first)
    return (days_left, -assignment["importance"])

# Sort assignments by due date and importance
assignments_sorted = sorted(assignments, key=sort_key)

# Generate HTML content
html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Assignment Planner</title>
    <style>
        body { font-family: Arial, sans-serif; }
        table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        th, td { padding: 10px; text-align: left; border: 1px solid #ddd; }
        th { background-color: #f2f2f2; }
        .low { background-color: green; color: white; }
        .medium { background-color: lightyellow; }
        .high { background-color: red; color: white; }
    </style>
</head>
<body>
    <h1>Assignment Planner</h1>
    <table>
        <tr>
            <th>Subject</th>
            <th>Assignment</th>
            <th>Due Date</th>
            <th>Days Left</th>
            <th>Importance</th>
        </tr>
"""

# Add sorted assignment rows
for assignment in assignments_sorted:
    due_date = datetime.datetime.strptime(assignment["due_date"], "%Y-%m-%d").date()
    days_left = (due_date - today).days
    color = get_color(due_date, assignment["importance"])
    unit = "days"
    if days_left == 1:
        unit = "day"
    
    html_content += f"""
        <tr style="background-color:{color};">
            <td>{assignment['subject']}</td>
            <td>{assignment['title']}</td>
            <td>{assignment['due_date']}</td>
            <td>{days_left} {unit}</td>
            <td>{assignment['importance']}</td>
        </tr>
    """

html_content += """
    </table>
</body>
</html>
"""

# Write the HTML content to a file
with open("planner.html", "w") as file:
    file.write(html_content)

print("HTML planner has been generated.")
