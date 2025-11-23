from sqlmodel import SQLModel, Session, create_engine, select, Field, delete

# קביעת סטרינג קונקשן
DB_URL = 'mysql+pymysql://root@localhost:3306/testdb'

# יצירת חיבור
engine = create_engine(DB_URL)

# יצירת סכמה
class User(SQLModel, table=True):
    __tablename__ = 'users'
    id: int | None = Field(primary_key=True)
    username: str = Field(min_length=2)

# SQLModel.metadata.drop_all(engine)
SQLModel.metadata.create_all(engine)

# יצירת decorator לשינוי דאטה
def change(func):
    def inner(*args, **kwargs):
        with Session(engine) as session:
            result = func(session, *args, **kwargs)
            session.commit()
            if result:
                session.refresh(result)
                return result
    return inner

# יצירת decorator לקריאת דאטה
def read(func):
    def inner(*args, **kwargs):
        with Session(engine) as session:
            return func(session, *args, **kwargs)
    return inner


# דוגמאות בסיסיות לשימושים
@read
def get(session: Session):
    return session.exec(select(User)).first()

@change
def create_user(session:Session, user):
    session.add(user)
    return user

@change
def delete_all(session, entity):
    session.exec(delete(entity))

@change    
def delete_user_by_pk(session, pk):
    user = session.get(User, pk)
    session.delete(user)


create_user(User(username="Mark"))