from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

ZIP_PRICES = {
    "75028": 1499,
    "10001": 1699,
    "90210": 1799
}


class PriceRequest(BaseModel):
    productId: str
    zipCode: str


@app.post("/price")
def get_price(data: PriceRequest):
    price = ZIP_PRICES.get(data.zipCode, 1299)

    return {
        "productId": data.productId,
        "zipCode": data.zipCode,
        "price": price
    }


@app.get("/")
def root():
    return {"message": "ZIP Pricing API is running"}