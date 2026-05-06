import numpy as np
from PIL import Image

rgb_image = Image.open("C:/Users/ASUS/Downloads/cat.jpg")
for_inf = np.array(rgb_image)
image = for_inf[..., :3]
chb = np.array([0.299, 0.587, 0.114])
kr = np.array([-0.168736, -0.331236, 0.960789])
res = np.dot(image,chb)
print(res.shape)
#rgb_image.convert("L").show()
res = Image.fromarray(res)
res.show()