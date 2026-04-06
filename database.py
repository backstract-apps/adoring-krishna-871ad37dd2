

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-10bb2c62200f40c3a395fbd6c07fb4cc-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU0NTE5ODksInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2MTJmLTQxMDEtN2E2Ni1hMjhkLWY0ODFiZmQ2YjFkYyJdfSwicnciOnsibnMiOlsiMDE5ZDYxMmYtNDEwMS03YTY2LWEyOGQtZjQ4MWJmZDZiMWRjIl19fSwicmlkIjoiNGNmMWE5NTAtMmYyOS00YTdhLWI0MDktMjI4M2Y5OTY5OWMyIn0.6KtDJlRrmILWHUfI7AzdtGJ2k61jqjn6ss77CaOmogCxVHVdfnhTSKb7R0fbX0odITwqVFF_WXGoCZmFZQhPCQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

