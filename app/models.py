from sqlalchemy import Column, Integer
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.ext.declarative import declarative_base
import uuid

Base = declarative_base()

class Wallet(Base):
    __tablename__ = "wallets"

    id = Column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # store amounts in integer units (cents)
    balance = Column(
        Integer,
        nullable=False,
        default=0
    )

    def __repr__(self):
        return f"<Wallet id={self.id} balance={self.balance}>"
