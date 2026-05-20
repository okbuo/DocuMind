"""Initial migration: create tables

Revision ID: 0001
Revises: 
Create Date: 2026-05-20

"""
from alembic import op
import sqlalchemy as sa

revision = '0001'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'tenants',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('name', sa.String, nullable=False, unique=True)
    )
    op.create_table(
        'users',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('tenant_id', sa.Integer, sa.ForeignKey('tenants.id'), nullable=False),
        sa.Column('email', sa.String, unique=True, nullable=False),
        sa.Column('hashed_password', sa.String, nullable=False),
        sa.Column('is_admin', sa.Boolean, default=False)
    )
    op.create_table(
        'documents',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('tenant_id', sa.Integer, sa.ForeignKey('tenants.id'), nullable=False),
        sa.Column('uploader_id', sa.Integer, sa.ForeignKey('users.id')),
        sa.Column('filename', sa.String, nullable=False),
        sa.Column('status', sa.String, default='PENDING'),
        sa.Column('created_at', sa.DateTime, server_default=sa.func.now()),
        sa.Column('extracted_text', sa.Text),
        sa.Column('summary', sa.Text)
    )
    op.create_table(
        'api_keys',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('tenant_id', sa.Integer, sa.ForeignKey('tenants.id'), nullable=False),
        sa.Column('key', sa.String, unique=True, nullable=False),
        sa.Column('label', sa.String, nullable=False)
    )

def downgrade():
    op.drop_table('api_keys')
    op.drop_table('documents')
    op.drop_table('users')
    op.drop_table('tenants')

