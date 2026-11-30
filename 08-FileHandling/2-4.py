###
# Saves to a file a list of employees working at a specified position.
#

# file names
employees_file = 'it_company.csv'
position_file = 'software_engineer.txt'

# Position
job_title = 'Software Engineer'

software_enginers_list = ''
with open(employees_file) as file:
    content = file.read()
    content_sorted = content.splitlines()
    for line in content_sorted:
        if job_title in line:
            software_enginers_list += line + '\n'



# write selected employees to a file
with open(position_file, 'w') as file:
    file.write(f'{software_enginers_list}')


