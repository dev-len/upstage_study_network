# import requests

# BASE_URL = "https://jsonplaceholder.typicode.com/posts" 
# def get_post(post_id): 
#     resp = requests.get(f"{BASE_URL}/{post_id}") 
#     print("===== HTTP Response 분석 =====") 
#     print("1) Status Code:", resp.status_code) 
#     print("2) Headers:", resp.headers) 
#     print("3) Body(text):", resp.text) 
#     print("4) Body(json):", resp.json()) 
#     print("==============================") 
#     return resp.json()

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def main():
    # get_post(1)
    return {"message": "Hello World"}
