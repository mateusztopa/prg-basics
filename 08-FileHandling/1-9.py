###
# Prints employees employed in a specified position.
#

# Employee List
file_name = 'it_company.csv'

# Position
job_title = 'Software Engineer'

with open(file_name) as file:
    content = file.read()
    content_sorted = content.splitlines()
    for line in content_sorted:
        if job_title in line:
            print(line)