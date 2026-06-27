from index import build_index

status = build_index()

if status == 1:
    print("Exists")
else:
    print("Created")