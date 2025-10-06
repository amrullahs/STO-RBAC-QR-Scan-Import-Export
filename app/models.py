import reflex as rx
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    ForeignKey,
    DateTime,
    Date,
    UniqueConstraint,
    Enum as SQLAlchemyEnum,
    func,
)
from sqlalchemy.orm import relationship, declarative_base
from enum import Enum

Base = declarative_base()


class STOStatus(Enum):
    OPEN = "open"
    ONPROGRESS = "onprogress"
    CLOSE = "close"


class Role(Base):
    __tablename__ = "roles"
    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)
    description = Column(Text)
    users = relationship("User", back_populates="role")


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String(80), unique=True, nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    full_name = Column(String(120), nullable=False)
    password_hash = Column(String(255), nullable=False)
    role_id = Column(Integer, ForeignKey("roles.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True), default=func.now(), onupdate=func.now()
    )
    role = relationship("Role", back_populates="users")
    workgroups = relationship(
        "WorkGroup", secondary="workgroup_users", back_populates="users"
    )


class WorkGroup(Base):
    __tablename__ = "workgroups"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True), default=func.now(), onupdate=func.now()
    )
    users = relationship(
        "User", secondary="workgroup_users", back_populates="workgroups"
    )


class WorkGroupUser(Base):
    __tablename__ = "workgroup_users"
    id = Column(Integer, primary_key=True)
    workgroup_id = Column(
        Integer, ForeignKey("workgroups.id", ondelete="CASCADE"), nullable=False
    )
    user_id = Column(
        Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    __table_args__ = (
        UniqueConstraint("workgroup_id", "user_id", name="_workgroup_user_uc"),
    )


class Workstation(Base):
    __tablename__ = "workstations"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True), default=func.now(), onupdate=func.now()
    )
    items = relationship(
        "Item", secondary="workstation_items", back_populates="workstations"
    )


class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True)
    item_code = Column(String(100), unique=True, nullable=False)
    item_name = Column(String(255), nullable=False)
    uom = Column(String(50))
    image_url = Column(Text)
    default_storage = Column(String(100))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True), default=func.now(), onupdate=func.now()
    )
    workstations = relationship(
        "Workstation", secondary="workstation_items", back_populates="items"
    )


class WorkstationItem(Base):
    __tablename__ = "workstation_items"
    id = Column(Integer, primary_key=True)
    workstation_id = Column(
        Integer, ForeignKey("workstations.id", ondelete="CASCADE"), nullable=False
    )
    item_id = Column(
        Integer, ForeignKey("items.id", ondelete="CASCADE"), nullable=False
    )
    __table_args__ = (
        UniqueConstraint("workstation_id", "item_id", name="_workstation_item_uc"),
    )


class STOPeriod(Base):
    __tablename__ = "sto_periods"
    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    status = Column(
        SQLAlchemyEnum(STOStatus, name="sto_status"), default=STOStatus.OPEN
    )
    created_by = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True), default=func.now(), onupdate=func.now()
    )


class STOWorkstation(Base):
    __tablename__ = "sto_workstations"
    id = Column(Integer, primary_key=True)
    sto_period_id = Column(
        Integer, ForeignKey("sto_periods.id", ondelete="CASCADE"), nullable=False
    )
    workstation_id = Column(
        Integer, ForeignKey("workstations.id", ondelete="CASCADE"), nullable=False
    )
    workgroup_id = Column(
        Integer, ForeignKey("workgroups.id", ondelete="CASCADE"), nullable=False
    )
    status = Column(
        SQLAlchemyEnum(STOStatus, name="sto_status"), default=STOStatus.OPEN
    )
    created_by = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True), default=func.now(), onupdate=func.now()
    )
    __table_args__ = (
        UniqueConstraint(
            "sto_period_id", "workstation_id", name="_sto_period_workstation_uc"
        ),
    )


class STOTransaction(Base):
    __tablename__ = "sto_transactions"
    id = Column(Integer, primary_key=True)
    sto_period_id = Column(
        Integer, ForeignKey("sto_periods.id", ondelete="CASCADE"), nullable=False
    )
    sto_workstation_id = Column(
        Integer, ForeignKey("sto_workstations.id", ondelete="CASCADE"), nullable=False
    )
    workstation_id = Column(
        Integer, ForeignKey("workstations.id", ondelete="CASCADE"), nullable=False
    )
    workgroup_id = Column(
        Integer, ForeignKey("workgroups.id", ondelete="CASCADE"), nullable=False
    )
    item_id = Column(
        Integer, ForeignKey("items.id", ondelete="CASCADE"), nullable=False
    )
    storage = Column(String(100), nullable=False)
    main_storage = Column(Integer, default=0)
    wip_storage = Column(Integer, default=0)
    ng_storage = Column(Integer, default=0)
    total_qty = Column(Integer, default=0)
    user_id = Column(Integer, ForeignKey("users.id"))
    status = Column(
        SQLAlchemyEnum(STOStatus, name="sto_status"), default=STOStatus.OPEN
    )
    start_sto = Column(DateTime(timezone=True))
    end_sto = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True), default=func.now(), onupdate=func.now()
    )
    __table_args__ = (
        UniqueConstraint(
            "sto_period_id",
            "sto_workstation_id",
            "item_id",
            "storage",
            name="_sto_transaction_uc",
        ),
    )