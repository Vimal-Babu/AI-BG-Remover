from rembg import remove
from PIL import Image
import io

input_path = 'pappu.jpg'
output_path = 'no_bg_image.png'

with open(input_path,'rb') as i:
    print(i,"image in the binary form")
    input_data = i.read()
    
output_data = remove(input_data)

with open(output_path, 'wb') as o:
    o.write(output_data)
    
print("Background removed successfully!")