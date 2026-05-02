

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-50a8a1c35d0b4500849471724400d3c6-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc3NjAzMDAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRlYWM1LTQ5MDEtN2E3OC04MTZjLTcwZDdmYjY2MjU4MiJdfSwicnciOnsibnMiOlsiMDE5ZGVhYzUtNDkwMS03YTc4LTgxNmMtNzBkN2ZiNjYyNTgyIl19fSwicmlkIjoiNTY3NDdiMmQtOGVhMS00YTZkLWE5YjMtMGJkYTI3NTNhM2Y3In0.9R_rYCLLW5TVpdbWtId3qnFV4pu8Zv64ip-Hq6otzwllzFlFpVCFR4vbdZFVeczg2KMxB1eKuzcNo9Zu4TKGBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

