items = {}

while True:
    try:
        item = input().strip().upper()
    except EOFError:
        print()
        break

    if item:
        items[item] = items.get(item, 0) + 1

for item in sorted(items):
    print(items[item], item)
