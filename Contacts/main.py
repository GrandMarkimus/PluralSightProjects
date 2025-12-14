contacts = {
    'number': 4,
    'students':
        [
            {'name':'Lt Columbo', 'email':'columbo1@detective.com'},
            {'name':'Lt Kojak', 'email':'kojak69@detective.com'},
            {'name':'', 'email':'columbo1@detective.com'}
        ]
}

print ('Student emails:')

for student in contacts['students']:
    print(student['email'])
print(contacts['number'])