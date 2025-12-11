from alembic import op
import sqlalchemy as sa
import sqlalchemy.dialects.postgresql as pg

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "wallets",
        sa.Column(
            "id",
            pg.UUID(as_uuid=True),
            primary_key=True,
            nullable=False
        ),
        sa.Column(
            "balance",
            sa.Integer(),
            nullable=False,
            server_default="0"
        )
    )


def downgrade():
    op.drop_table("wallets")
