import tomlkit

doc = tomlkit.parse("ports = [\n    8000, 8001,  # dev\n]\n")
doc["ports"].append(9000)

print(doc.as_string())
print(tomlkit.parse(doc.as_string())["ports"])
