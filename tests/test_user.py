requests = [
    {
        "id": 1,
        "equipment": "Printer",
        "status": "new",
        "priority": "high"
    },
    {
        "id": 2,
        "equipment": "Scanner",
        "status": "completed",
        "priority": "low"
    },
    {
        "id": 3,
        "equipment": "Monitor",
        "status": "new",
        "priority": "medium"
    },
    {
        "id": 4,
        "equipment": "Keyboard",
        "status": "new",
        "priority": "high"
    }
]

new_requests = [ ]
for request in requests:
     if request.get("status") == "new":
         new_requests.append(request)

for request in new_requests:
        print(request.get("equipment"))
print("Всего новых заявок:", len(new_requests))
