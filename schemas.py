from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class UserBase(BaseModel):
    name: str
    email: str
    role: str


class UserCreate(UserBase):
    password: str


class UserRead(UserBase):
    id: int


class SubjectBase(BaseModel):
    name: str


class SubjectCreate(SubjectBase):
    pass


class SubjectRead(SubjectBase):
    id: int


class TutorProfileBase(BaseModel):
    bio: Optional[str] = None
    hourly_rate: float


class TutorProfileCreate(TutorProfileBase):
    user_id: int
    subject_ids: List[int]


class TutorProfileRead(TutorProfileBase):
    id: int
    user: UserRead
    subjects: List[SubjectRead]


class BookingBase(BaseModel):
    date: datetime
    status: str


class BookingCreate(BaseModel):
    student_id: int
    tutor_id: int
    date: datetime


class BookingRead(BookingBase):
    id: int
    student_id: int
    tutor_id: int


class ReviewBase(BaseModel):
    rating: int
    comment: Optional[str] = None


class ReviewCreate(ReviewBase):
    booking_id: int


class ReviewRead(ReviewBase):
    id: int
    booking_id: int
