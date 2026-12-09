import requests

# def load_image(image_url, path):
#     response = requests.get(image_url)
#     image = response.content
#     with open(path, "wb") as f:
#         f.write(image)
#
# url = "https://www.rusfootball.info/uploads/posts/2024-05/1717058065_42b5aaf8-90bb-44c0-8876-6f8e70a39bb6.jpeg"
# path = "img.jpg"
#
# load_image(url, path)

def load_caravelle(search_url, path):
    print(requests.get(search_url))
    # result = response.content
    # with open(path, "wb") as f:
    #     f.write(result)



url = "https://auto.ru/moskva/cars/volkswagen/caravelle-long/all/"
path = "result.txt"

load_caravelle(url, path)