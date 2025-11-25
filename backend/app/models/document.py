import datetime
from sqlalchemy import (
    Column, String, DateTime, Integer, Enum, Text, func
)
from database import Base


class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    filename = Column(String(255), nullable=True)  # Original filename
    file_path = Column(String(500), nullable=True)  # File path (s3://bucket/key format)
    department_id = Column(Integer, nullable=True)  # Department ID
    status = Column(String(50), nullable=False, default="uploading")  # Changed from Enum to String
    department_type = Column(String(100), nullable=True)  # Department type
    created_by = Column(String(255), nullable=True)  # User who created the document
    total_pages = Column(Integer, nullable=False, default=0)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    def __init__(self, data: dict):
        if "id" in data:
            self.id = data.get("id")
        self.filename = data.get("filename")
        self.file_path = data.get("file_path") or data.get("s3_path")  # Support backward compatibility when creating
        self.department_id = data.get("department_id")
        self.status = data.get("status", "uploading")
        self.department_type = data.get("department_type")
        self.created_by = data.get("created_by")
        self.total_pages = data.get("total_pages", 0)

    def __repr__(self):
        return str(self.as_dict())

    def as_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

    @property
    def serialize(self):
        return {
            "id": self.id,
            "filename": self.filename,
            "file_path": self.file_path,
            "department_id": self.department_id,
            "status": self.status,
            "department_type": self.department_type,
            "created_by": self.created_by,
            "total_pages": self.total_pages,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

