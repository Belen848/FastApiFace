from fastapi import APIRouter, UploadFile, File, HTTPException
from src.recognition import verify_face  
from src.models import UserInfo

router = APIRouter()

@router.post("/mfa/verify")
async def mfa_verify(username: str, image: UploadFile = File(...)):
   
    try:
        img_bytes = await image.read()
        valid = verify_face(username, img_bytes) 

        if valid:
            return {"result": "ok"}
        else:
            raise HTTPException(status_code=403, detail="Face verification failed")

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
