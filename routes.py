from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/information/')
async def get_information(db: Session = Depends(get_db)):
    try:
        return await service.get_information(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/information/id/')
async def get_information_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_information_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/information/id/')
async def put_information_id(raw_data: schemas.PutInformationId, db: Session = Depends(get_db)):
    try:
        return await service.put_information_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/information/')
async def post_information(raw_data: schemas.PostInformation, db: Session = Depends(get_db)):
    try:
        return await service.post_information(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/information/id/')
async def delete_information_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_information_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

