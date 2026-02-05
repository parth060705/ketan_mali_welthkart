# from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Enum
# from sqlalchemy.orm import relationship
# from datetime import datetime
# from app.database import Base
# import uuid
# import enum

# # -------------------------
# # ENUM DEFINITIONS
# # -------------------------

# class RoleEnum(str, enum.Enum):
#     user = "user"
#     admin = "admin"

# class User(Base):
#     __tablename__ = "users"
#     id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
#     name = Column(String(100), nullable=False)
#     username = Column(String(100), unique=True, nullable=False)
#     email = Column(String(255), unique=True, nullable=False)
#     role = Column(Enum(RoleEnum, native_enum=False), nullable=False, default=RoleEnum.user)
#     password = Column(String(255), nullable=False)
#     created_at = Column(DateTime, default=datetime.utcnow)
#     updatedAt = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow) 
