import numpy as np

for_zeros = np.zeros((2, 2), dtype=np.uint8, order='C', like=None)
print(for_zeros)

import numpy as np
from PIL import Image

# Загрузка изображения
rgb_image = Image.open("C:/Users/ASUS/Downloads/cat.jpg")
for_inf = np.array(rgb_image)
image = for_inf[..., :3]

chb = np.array([0.299, 0.587, 0.114])
bw_image = np.dot(image, chb).astype(np.uint8)

red_channel = image.copy()
red_channel[:, :, 1] = 0
red_channel[:, :, 2] = 0

green_channel = image.copy()
green_channel[:, :, 0] = 0
green_channel[:, :, 2] = 0

blue_channel = image.copy()
blue_channel[:, :, 0] = 0
blue_channel[:, :, 1] = 0

bw_pil = Image.fromarray(bw_image)
red_pil = Image.fromarray(red_channel)
green_pil = Image.fromarray(green_channel)
blue_pil = Image.fromarray(blue_channel)

bw_pil.show()

red_pil.show()

green_pil.show()


blue_pil.show()