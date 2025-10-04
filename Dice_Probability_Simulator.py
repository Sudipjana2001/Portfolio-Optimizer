import random

rolls = int(input("Number of rolls: "))
results = {i: 0 for i in range(1, 7)}

for _ in range(rolls):
    results[random.randint(1, 6)] += 1

print("\nOutcome frequencies:")
for face, count in results.items():
    print(f"{face}: {count} times ({count/rolls*100:.2f}%)")
