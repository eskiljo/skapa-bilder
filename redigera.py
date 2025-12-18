from PIL import Image, ImageEnhance, ImageOps

cat = Image.open("cat.webp")
# bw_cat = cat.convert("L")
bw_cat = cat
c_cat = ImageEnhance.Contrast(bw_cat).enhance(1.2)
dark_kitty = ImageEnhance.Brightness(c_cat).enhance(0.75)
dark_kitty.save("lord_voldemeow.jpg")

voldemeow = Image.open("lord_voldemeow.jpg")
voldemeow_expand = ImageOps.expand(voldemeow, 50, "green")
voldemeow_scale = ImageOps.scale(voldemeow_expand, 0.25)
voldemeow_mirror = ImageOps.mirror(voldemeow_scale)
voldemeow_mirror.save("lord_voldemeow2.jpg")
