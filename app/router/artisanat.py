import uuid
from typing import Optional, List

from app.utils import utils
from app.database import database
from app.database.models import models
from app.database.schemas import schemas
from sqlalchemy.orm import Session
from fastapi import APIRouter, status, Form, UploadFile, File, Depends, HTTPException

router = APIRouter(prefix="/artisanats", tags=["Artisanats"])

ALLOW_FILE_EXTENSION = ['jpeg', 'png', 'jpg']
PUBLIC_PATH = 'app/uploads/artisanats'

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_artisanat(art_name:str=Form(...), description:Optional[str]=Form(...), image:UploadFile=File(None), db: Session = Depends(database.get_db)):
    is_exist = db.query(models.Artisanat).filter(models.Artisanat.art_name == art_name).first()
    if is_exist:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cet artisanat existe déjà")
    new_artisanat = models.Artisanat(art_name=art_name, description=description)
    new_artisanat.image_url = utils.upload_pictures(PUBLIC_PATH, image, ALLOW_FILE_EXTENSION)
    db.add(new_artisanat)
    db.commit()
    return {"message":"Artisanat créée"}


@router.post("/{artisanat_id}", status_code=status.HTTP_201_CREATED)
def create_artisanat_type(artisanat_id: uuid.UUID, type_name:str=Form(...), description:Optional[str]=Form(...), price:int=Form(...), stock:int=Form(...), image:UploadFile=File(None), db: Session = Depends(database.get_db)):
    is_exist = db.query(models.ArtisanatType).filter(models.ArtisanatType.type_name == type_name and models.ArtisanatType.artisanat_id == artisanat_id).first()
    if is_exist:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cet type d' artisanat existe déjà")
    new_artisanat_type = models.ArtisanatType(type_name=type_name, description=description, price=price, stock=stock, artisanat_id=artisanat_id)
    new_artisanat_type.image_url = utils.upload_pictures(PUBLIC_PATH, image, ALLOW_FILE_EXTENSION)
    db.add(new_artisanat_type)
    db.commit()

    return {"message":"Le type artisanat est créée"}


@router.get("/", status_code=status.HTTP_200_OK, response_model=List[schemas.Artisanat])
def get_all_artisanats(db: Session = Depends(database.get_db)):
    return db.query(models.Artisanat).all()


@router.get("/{artisanat_id}", status_code=status.HTTP_200_OK, response_model=schemas.Artisanat)
def get_all_artisanats(artisanat_id: uuid.UUID,db: Session = Depends(database.get_db)):
    artisanat = db.query(models.Artisanat).filter(models.Artisanat.id == artisanat_id).first()
    if not artisanat:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Article non trouvé")
    return artisanat


