from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

promo_codes_db = {
    "SUMMER25": {
        "code": "SUMMER25",
        "discount_rate": 0.15,
        "max_budget": 50000000,
        "is_active": True
    },
    "WELCOME50": {
        "code": "WELCOME50",
        "discount_rate": 0.50,
        "max_budget": 10000000,
        "is_active": False
    }
}

class PromoInternal(BaseModel):
    code: str
    discount_rate: float
    max_budget: int
    is_active: bool

class PromoPublic(BaseModel):
    code: str
    discount_rate: float

@app.get("/promos/{code}", response_model=PromoPublic)
def get_promo(code: str):
    promo = promo_codes_db.get(code)

    if promo is None:
        raise HTTPException(
            status_code=404,
            detail="Mã giảm giá không tồn tại"
        )

    if promo["is_active"] == False:
        raise HTTPException(
            status_code=400,
            detail="Mã giảm giá đã hết hạn sử dụng"
        )

    return promo