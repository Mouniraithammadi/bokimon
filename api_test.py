"https://m.media-amazon.com/images/I/81RZQLJNpEL.jpg"
import requests
import base64


app_url = "http://localhost"


image_path = "dh2/app/images/AXE_91.jpg"

image_url = "https://m.media-amazon.com/images/I/71BTKdajw7L.__AC_SX300_SY300_QL70_FMwebp_.jpg"

max_results = 100
def get_scoor(item):
    return item['scoor']
def predict(image_path=None , Image_url=None  , max_results=10):
    if Image_url:
        use_url = "1"
    else:
        use_url = "0"
    data = {
        "useURL": use_url,  
        "maxResults": max_results,
        "url":image_url
    }

    try:
        with open(image_path, 'rb') as file:
            files = {'upload': (image_path, file.read())}  
    except Exception as e:
        print(e)
        files  ={}



    response = requests.post(f"{app_url}/", data=data, files=files)

    if response.ok:
    
        json_response = response.json()
        # print(json_response)
    
        images = json_response['images']
        query_image = json_response['query_image']
        error = json_response['error']
        query_time = json_response['time']

    
        if not error:
           
            types = [image.get("imagepath").split("/")[-1].split("_")[0].replace("%20" ," ") for image in images]
            all_types = list(set(types))
            results = []
            scor = lambda type_ : types.count(type_)/len(types)
            for type_ in all_types:
                results.append({"type":type_ , "scoor" :scor(type_=type_)})
            results = sorted(results, key=get_scoor  ,reverse=True)
            return results
        else:
            return {"error": error}
    else:
        return {"error": "Failed to connect to the Flask app."}
print(predict(image_path=image_path))