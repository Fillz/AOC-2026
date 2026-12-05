lines = open(0).read().splitlines()

def instruction_fits(instruction_length, barcode):
  for i in range(0, instruction_length):
    j = i
    seen = set()
    while j < len(barcode):
      if barcode[j] == "?":
        j += instruction_length
        continue
      seen.add(barcode[j])
      if len(seen) > 1:
        return False
      j += instruction_length
  return True

def calculate(lines):
  total = 0
  for barcode in lines:
    for i in range(1, len(barcode) + 1):
      if i == len(barcode):
        total += i
        break
      if instruction_fits(i, list(barcode)):
        total += i
        break
  return total

print(calculate(lines))
print(calculate(["".join(lines)]))