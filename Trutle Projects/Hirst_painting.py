import colorgram

colors = colorgram.extract("hirst-3.jpg",10)
my_colors = []
for i in colors:
    rgb = i.rgb
    my_colors.append(list(rgb))

print(my_colors)

# colors_list = [[244, 241, 236], [225, 231, 238], [242, 235, 239], [235, 241, 237], [213, 157, 89], [238, 214, 95], [34, 106, 151], [126, 168, 198], [152, 76, 54], [208, 134, 163]]