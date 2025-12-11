from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID

from .database import get_session, engine
from .models import Base, Wallet
from .schemas import OperationRequest, WalletResponse

app = FastAPI(title="Wallet API")


# Create tables if someone runs without migrations (not a replacement for Alembic)
@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.post("/api/v1/wallets/{wallet_id}/operation", response_model=WalletResponse)
async def operate_wallet(
    wallet_id: UUID,
    op: OperationRequest,
    session: AsyncSession = Depends(get_session)
):
    # Check if wallet exists
    result = await session.execute(
        select(Wallet).where(Wallet.id == wallet_id)
    )
    wallet = result.scalar_one_or_none()

    # Auto-create wallet if missing
    if wallet is None:
        wallet = Wallet(id=wallet_id, balance=0)
        session.add(wallet)
        await session.commit()
        await session.refresh(wallet)

    # Handle operations
    if op.operation_type == "DEPOSIT":
        wallet.balance += op.amount

    elif op.operation_type == "WITHDRAW":
        if wallet.balance < op.amount:
            raise HTTPException(
                status_code=400,
                detail="Insufficient funds"
            )
        wallet.balance -= op.amount

    # Commit and return updated state
    await session.commit()
    await session.refresh(wallet)

    # Pydantic v2 equivalent of from_orm()
    return WalletResponse.model_validate(wallet)



@app.get("/api/v1/wallets/{wallet_id}", response_model=WalletResponse)
async def get_wallet(wallet_id: UUID, session: AsyncSession = Depends(get_session)):
    stmt = select(Wallet).where(Wallet.id == wallet_id)
    result = await session.execute(stmt)
    wallet = result.scalars().first()

    if wallet is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Wallet not found"
        )

    return WalletResponse.from_orm(wallet)
