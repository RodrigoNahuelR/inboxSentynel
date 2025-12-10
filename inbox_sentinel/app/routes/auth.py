from fastapi import APIRouter

router = APIRouter(tags=["Auth"])

@router.get("/test")
def test_auth():
    return {"msg": "auth works"}
