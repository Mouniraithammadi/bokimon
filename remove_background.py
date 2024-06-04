from rembg import remove 
from PIL import Image 
import os
from tqdm import tqdm
import io
def remove_back(input_path , output_path):
    input = Image.open(input_path) 
    output = remove(input) 
    output.save(output_path) 
def remove_back_from_byte(image_data):
    input_image = Image.open(io.BytesIO(image_data))
    output_image = remove(input_image)
    
    # Save the output image to a BytesIO object
    output_buffer = io.BytesIO()
    output_image.save(output_buffer, format='PNG')
    output_buffer.seek(0)
    
    return output_buffer.getvalue()
# if __name__ =="__main__":
#     input_paths = [f"dh/images/{path}" for path in os.listdir("dh/images") ]
#     extn = lambda path: f".{path.split('.')[-1]}"
#     output_paths = [f"dh/images/{path.replace(extn(path) , '_2.png' )}" for path in os.listdir("dh/images") ]
#     print("adding images without background for more search perfermence ...")
#     for i in tqdm(range(len(input_paths))):
#         remove_back(input_paths[i] , output_paths[i])

