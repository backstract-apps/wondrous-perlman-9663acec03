from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Enrollments(BaseModel):
    student_id: int
    course_id: int
    grade: Optional[str]=None


class ReadEnrollments(BaseModel):
    student_id: int
    course_id: int
    grade: Optional[str]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    course_name: str
    course_code: str
    credits: int


class ReadCourses(BaseModel):
    course_name: str
    course_code: str
    credits: int
    class Config:
        from_attributes = True


class Students(BaseModel):
    first_name: str
    last_name: str
    email: str
    date_of_birth: Optional[datetime.date]=None
    enrollment_date: Optional[datetime.date]=None


class ReadStudents(BaseModel):
    first_name: str
    last_name: str
    email: str
    date_of_birth: Optional[datetime.date]=None
    enrollment_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class MaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    query_params: Optional[str]=None
    style: Optional[str]=None
    message: Optional[str]=None


class ReadMaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    query_params: Optional[str]=None
    style: Optional[str]=None
    message: Optional[str]=None
    class Config:
        from_attributes = True




class PutStudentsStudentId(BaseModel):
    student_id: Union[int, float] = Field(...)
    first_name: str = Field(..., max_length=50)
    last_name: str = Field(..., max_length=50)
    email: str = Field(..., max_length=100)
    date_of_birth: Optional[Any]=None
    enrollment_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    first_name: str = Field(..., max_length=50)
    last_name: str = Field(..., max_length=50)
    email: str = Field(..., max_length=100)
    date_of_birth: Optional[str]=None
    enrollment_date: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteStudentsStudentIdQueryParams(BaseModel):
    """Query parameter validation for delete_students_student_id"""
    student_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetStudentsStudentIdQueryParams(BaseModel):
    """Query parameter validation for get_students_student_id"""
    student_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True
