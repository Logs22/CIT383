# lab3_group5_inclass
# Logan Bittner, Josh Draper, Prabesh Pandey

servers = [
#Computer#
{'name': 'web-01', 'cpu': 82, 'disk': 18, 'mem': 68, 'reachable': True, 'maintenance': False, 'location': 'dc-a', 'services': ['nginx', 'api']},
{'name': 'web-02', 'cpu': 55, 'disk': 7, 'mem': 71, 'reachable': False, 'maintenance': False, 'location': 'dc-a', 'services': ['nginx']},
{'name': 'critical-db', 'cpu': 77, 'disk': 29, 'mem': 93, 'reachable': False, 'maintenance': False, 'location': 'dc-b', 'services': ['postgres']},
{'name': 'batch-01', 'cpu': 64, 'disk': 52, 'mem': 49, 'reachable': True, 'maintenance': True, 'location': 'dc-b', 'services': ['etl']},
{'name': 'cache-01', 'cpu': 90, 'disk': 40, 'mem': 88, 'reachable': True, 'maintenance': False, 'location': 'dc-a', 'services': ['redis', 'metrics']},
]

comp = {
"high_cpu" : 0,
"low_disk": 0,
"high_mem" : 0,
"unreachable" : 0,
"skipped" : 0,
"checked" : 0
}

for computer in servers:
    if computer['cpu'] > 80:
        print("High CPU on",computer['name'])
        comp['high_cpu'] += 1
    if computer['disk'] <10:
        print("Low disk on",computer['name'])
        comp['low_disk'] += 1
    if computer['mem'] >= 90:
        print("High memory on",computer['name'])
        comp['high_mem'] += 1
    if computer['reachable'] is False:
        i = 0
        while i < 2:
            print(f"Retrying Connection on" ,computer['name'], "attempt", i + 1)
            i += 1
            comp['unreachable'] += 1
        print(computer['name'],"is unreachable after retries")
    if computer['maintenance'] is True:
        print(computer['name'], "in maintenance window. Skipping checks")
        comp['skipped'] += 1
    if computer['maintenance'] is False:
        comp['checked'] += 1
    if computer['name'] == 'critical-db' and computer['reachable'] is False:
        print(computer['name'], "is unreachable. Halting sweep")
    if computer['location'] == 'dc-a' and computer['services'] != 'metrics':
        print("Missing metrics in dc-a on", computer['name'])
print ()
print("Summary: ")
for number, count in comp.items():
    print(number,"\t", count)
