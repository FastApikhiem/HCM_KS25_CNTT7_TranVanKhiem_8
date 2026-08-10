from fastapi import FastAPI
from database import Base,engine

app = FastAPI(
    title="restaurant_management"
)
def response(
    "statuscode",
    "error",
    "message",
    "data"
):
    return 
    {
        "statusCode": 200,
        "error": null,
        "message": "Lấy danh sách món ăn thành công",
        "data": [
        {
        "id": 1,
        "name": "Phở Bò Special",
        "price": 120000.0,
        "category": {
        "id": 1,
        "name": "Món chính"
        }
        }
    ]
}
    