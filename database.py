

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-25f5a27000c5492780bd2d4e6ea74ddf-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ0Mzc3NzAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQyNGJiLTkzMDEtNzQwNS1iYzJkLThiODM5ZjZhNzZlZiJdfSwicnciOnsibnMiOlsiMDE5ZDI0YmItOTMwMS03NDA1LWJjMmQtOGI4MzlmNmE3NmVmIl19fSwicmlkIjoiZWU2NmM3NmMtNDg1Yi00ZDFhLWEyMDMtZjZlYTEwNjkzM2E1In0.FoN8c_pQGA3B6gWhZ6vXbtGL9ARu6N4y3XUw2suTe9pm4hdezKOSO6WtHGx5tlL5IgfhSxBHvrJo-Hv4gAJSCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

