from fastapi import FastAPI,HTTPException,Depends
from sqlalchemy import create_engine,Column,String,Integer
from sqlalchemy.orm import sessionmaker,declarative_base,Session
from pydantic import BaseModel

app=FastAPI()

database="sqlite:///./test.db"

engine=create_engine(
    database,
    connect_args={"check_same_thread":False}
)

sessionlocal=sessionmaker(bind=engine)

base=declarative_base()


class note(base):
    __tablename__ ="Digital Notes"

    id=Column(Integer, primary_key=True,index=True)
    username=Column(String)
    password=Column(String)
    detail_notes=Column(String)

base.metadata.create_all(bind=engine)

def get_db():
    db=sessionlocal()
    try:
        yield db
    finally:
        db.close()

class register(BaseModel):
    username:str
    password:str
    detail_notes:str
    id:int

class login(BaseModel):
    username:str
    password:str

@app.post("/register")
def registerpage(user:register,db:Session=Depends(get_db)):
    check_user_exist=db.query(note).filter(note.username==user.username).first()

    if check_user_exist:
        raise HTTPException(
            status_code=400,
            detail="UserName Already Exists"
        )
    
    newuser=note(
        username=user.username,
        password=user.password,
        detail_notes=user.detail_notes
    )

    db.add(newuser)
    db.commit()
    db.refresh(newuser)

    return{
        "meaasge":"User Registered Successfully",
        "data": {
            "id": newuser.id,
            "username": newuser.username,
            "detail_notes": newuser.detail_notes
        }
    }


@app.get("/user")
def get_user_detail(db:Session=Depends(get_db)):
    user=db.query(note).all()

    return{
        "Total Users : " : len(user),
        "data": user
    }
    


    
   

