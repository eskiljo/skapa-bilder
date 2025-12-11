from PIL import Image, ImageEnhance

cat = Image.open("cat.webp")
bw_cat = cat.convert("L")
c_cat = ImageEnhance.Contrast(bw_cat).enhance(1.2)
dark_kitty = ImageEnhance.Brightness(c_cat).enhance(0.75)
dark_kitty.save("lord_voldemeow.jpg")