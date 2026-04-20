colours = ["red", "blue", "green", "yellow", "pink", "black", "white"]
indexs_removed = (0 ,2, 5)
revised_colour = []
for index, i in enumerate(colours):
    if index not in indexs_removed:
        revised_colour.append(i)
print(f"revised list: {revised_colour}")        