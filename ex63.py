def comencen_per(llista, lletra):
    return list(filter(lambda p: p.startswith(lletra), llista))

print(comencen_per(["maria", "manta", "peu", "ma"], "p"))
print(comencen_per(["maria", "manta", "peu", "ma"], "m"))
