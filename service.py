from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
from resources import ResourceManager

import httpx


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


async def get_students(request: Request, db: Session, resources: ResourceManager):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def put_students_student_id(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PutStudentsStudentId,
):
    student_id: Union[int, float] = raw_data.student_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    date_of_birth: datetime.date = raw_data.date_of_birth
    enrollment_date: datetime.date = convert_to_datetime(raw_data.enrollment_date)

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {
            "email": email,
            "last_name": last_name,
            "first_name": first_name,
            "student_id": student_id,
            "date_of_birth": date_of_birth,
            "enrollment_date": enrollment_date,
        }.items():
            setattr(students_edited_record, key, value)

        db.commit()

        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_edited_record": students_edited_record},
    }
    return res


async def delete_students_student_id(
    request: Request,
    db: Session,
    resources: ResourceManager,
    student_id: Union[int, float],
):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_deleted": students_deleted},
    }
    return res


async def post_image(
    request: Request, db: Session, resources: ResourceManager, image_upload: UploadFile
):

    # S3 Upload Operation - Platform Provisioned
    resource_id, resource_type = resources.get_resource_info(
        "resource_storage_09267966926e47bb9c7e0a4ca0119571"
    )
    api_base_path = resources.get_api_base_path(resource_type)

    # Stream file without loading into memory
    await image_upload.seek(0)  # Reset file pointer
    async with httpx.AsyncClient() as client:
        upload_params = {}
        upload_params["object_key"] = f"folder/{image_upload.filename}"

        upload_response = await client.post(
            f"{resources.platform_base_url}{api_base_path}/{resource_id}/files",
            headers=await resources.get_platform_auth_headers(),
            files={
                "file": (
                    upload_params.get("object_key", image_upload.filename),
                    image_upload.file,
                    image_upload.content_type,
                )
            },
            params=upload_params,
        )
        response_data = upload_response.json()
    upload_file = response_data.get("value", response_data)

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"image_upload": request.headers.get("connection")},
    }
    return res


async def post_students(
    request: Request,
    db: Session,
    resources: ResourceManager,
    raw_data: schemas.PostStudents,
):
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    date_of_birth: str = raw_data.date_of_birth
    enrollment_date: str = convert_to_datetime(raw_data.enrollment_date)

    record_to_be_added = {
        "email": email,
        "last_name": last_name,
        "first_name": first_name,
        "date_of_birth": date_of_birth,
        "enrollment_date": enrollment_date,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    try:
        a = "shivam"
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    variable1: str = "shivam"

    variable1 = first_name

    try:
        list = [1, 2, 3, 4]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    list1 = []  # Creating new list

    # Add element to the list 'list1'
    list1.insert(0, "shivam")

    dic11 = {}  # Creating new dict

    jhgjhgj = dic11.get("1")

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "dic": jhgjhgj,
            "var1": a,
            "list1": list1,
            "variable1": variable1,
            "students_inserted_record": students_inserted_record,
        },
    }
    return res


async def get_students_student_id(
    request: Request,
    db: Session,
    resources: ResourceManager,
    student_id: Union[int, float],
):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_one": students_one},
    }
    return res


async def post_string(
    request: Request,
    db: Session,
    resources: ResourceManager,
    string_upload: str,
    image: UploadFile,
):

    string_upload = 5

    # S3 Upload Operation - Platform Provisioned
    resource_id, resource_type = resources.get_resource_info(
        "resource_storage_09267966926e47bb9c7e0a4ca0119571"
    )
    api_base_path = resources.get_api_base_path(resource_type)

    # Stream file without loading into memory
    await image.seek(0)  # Reset file pointer
    async with httpx.AsyncClient() as client:
        upload_params = {}
        upload_params["object_key"] = image.filename

        upload_response = await client.post(
            f"{resources.platform_base_url}{api_base_path}/{resource_id}/files",
            headers=await resources.get_platform_auth_headers(),
            files={
                "file": (
                    upload_params.get("object_key", image.filename),
                    image.file,
                    image.content_type,
                )
            },
            params=upload_params,
        )
        response_data = upload_response.json()
    image_upload_url = response_data.get("value", response_data)

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"image": None, "string": True},
    }
    return res


async def get_list(request: Request, db: Session, resources: ResourceManager):

    list3 = []  # Creating new list

    # Add element to the list 'list3'
    list3.insert(0, "aish")

    header - host = list3[0]

    list3[0] = aishwinder

    0 = len(list3)

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"listdata": None},
    }
    return res


async def post_lists(request: Request, db: Session, resources: ResourceManager):

    list4 = []  # Creating new list

    # Add element to the list 'list4'
    list4.insert(0, "aish")

    listdisplay = list4[0]

    list4[0] = aishwinder

    0 = len(list4)

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def get_listss(request: Request, db: Session, resources: ResourceManager):

    list6 = []  # Creating new list

    # Add element to the list 'list6'
    list6.insert(0, 2)

    elementget = list6[0]

    # Add element to the list 'list6'
    list6.append(3)

    exist = "2" in list6

    getlenght = len(list6)

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {
            "getlenght": getlenght,
            "elementget": elementget,
            "listdetail": list6,
            "checkelement": "exist",
            "listinsertdata": list6,
        },
    }
    return res
