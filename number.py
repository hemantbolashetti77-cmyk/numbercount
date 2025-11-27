import sys

if len(sys.argv)==1:
  script_name=sys.argv[0]
  num=[int(arg) for arg in sys.argv[1:]]
else:
    num = [50,20,30,60]

even_count = 0
odd_count = 0

for n in num:
    if n % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print(f"Total Even Numbers: {even_count}")
print(f"Total Odd Numbers: {odd_count}")
