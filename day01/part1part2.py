lines = open(0).read().splitlines()

id_count = dict()

for line in lines:
  id_val = int(line)
  id_count[id_val] = (id_count[id_val] if id_count.get(id_val) is not None else 0) + 1

id_list = [{"key": i, "value": id_count[i]} for i in id_count.keys()]
id_list.sort(key=lambda x: x["value"], reverse=True)
print(id_list[0]["key"] * id_list[1]["key"] * id_list[2]["key"])

id_list.sort(key=lambda x: x["value"])
print(id_list[0]["key"] * id_list[1]["key"] * id_list[2]["key"])
