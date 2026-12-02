import requests
 
api_end_point="https://jsonplaceholder.typicode.com/posts"
response= requests.get(url=api_end_point)
response = response.json()
for i in response:
    print(i)
# print(response)


# print(dir(response))
# for i in response.items():
#     print(i)