from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_information(db: Session):

    query = db.query(models.Information)

    information_all = query.all()
    information_all = (
        [new_data.to_dict() for new_data in information_all]
        if information_all
        else information_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"information_all": information_all},
    }
    return res


async def get_information_id(db: Session, id: int):

    query = db.query(models.Information)
    query = query.filter(and_(models.Information.id == id))

    information_one = query.first()

    information_one = (
        (
            information_one.to_dict()
            if hasattr(information_one, "to_dict")
            else vars(information_one)
        )
        if information_one
        else information_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"information_one": information_one},
    }
    return res


async def put_information_id(db: Session, raw_data: schemas.PutInformationId):
    id: int = raw_data.id
    record_type: str = raw_data.record_type
    details: str = raw_data.details
    created_at: str = raw_data.created_at

    query = db.query(models.Information)
    query = query.filter(and_(models.Information.id == id))
    information_edited_record = query.first()

    if information_edited_record:
        for key, value in {
            "id": id,
            "details": details,
            "created_at": created_at,
            "record_type": record_type,
        }.items():
            setattr(information_edited_record, key, value)

        db.commit()
        db.refresh(information_edited_record)

        information_edited_record = (
            information_edited_record.to_dict()
            if hasattr(information_edited_record, "to_dict")
            else vars(information_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"information_edited_record": information_edited_record},
    }
    return res


async def post_information(db: Session, raw_data: schemas.PostInformation):
    record_type: str = raw_data.record_type
    details: str = raw_data.details
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "details": details,
        "created_at": created_at,
        "record_type": record_type,
    }
    new_information = models.Information(**record_to_be_added)
    db.add(new_information)
    db.commit()
    db.refresh(new_information)
    information_inserted_record = new_information.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"information_inserted_record": information_inserted_record},
    }
    return res


async def delete_information_id(db: Session, id: int):

    query = db.query(models.Information)
    query = query.filter(and_(models.Information.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        information_deleted = record_to_delete.to_dict()
    else:
        information_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"information_deleted": information_deleted},
    }
    return res
