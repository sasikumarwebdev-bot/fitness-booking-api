from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import models, schemas, auth, database
import pytz
from datetime import datetime

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Fitness Booking API")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Fitness Booking API!"}


@app.post("/signup", status_code=status.HTTP_201_CREATED)
def signup(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_password = auth.get_password_hash(user.password)
    new_user = models.User(name=user.name, email=user.email, password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "User created successfully"}

@app.post("/login", response_model=schemas.Token)
def login(user_credentials: schemas.UserLogin, db: Session = Depends(database.get_db)):
    user = db.query(models.User).filter(models.User.email == user_credentials.email).first()
    
    if not user or not auth.verify_password(user_credentials.password, user.password):
        raise HTTPException(status_code=403, detail="Invalid Credentials")
    
    access_token = auth.create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}


@app.post("/classes", response_model=schemas.ClassResponse)
def create_class(
    class_data: schemas.ClassCreate, 
    db: Session = Depends(database.get_db), 
    current_user: models.User = Depends(auth.get_current_user)
):
    new_class = models.FitnessClass(
        name=class_data.name,
        date_time=class_data.dateTime,
        instructor=class_data.instructor,
        available_slots=class_data.availableSlots
    )
    db.add(new_class)
    db.commit()
    db.refresh(new_class)
    return new_class

@app.get("/classes", response_model=List[schemas.ClassResponse])
def get_classes(db: Session = Depends(database.get_db)):
    now = datetime.now()
    classes = db.query(models.FitnessClass).filter(models.FitnessClass.date_time > now).all()
    return classes


@app.post("/book")
def book_class(
    booking_data: schemas.BookingCreate,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    fitness_class = db.query(models.FitnessClass).filter(models.FitnessClass.id == booking_data.class_id).first()
    if not fitness_class:
        raise HTTPException(status_code=404, detail="Class not found")

    if fitness_class.available_slots < 1:
        raise HTTPException(status_code=400, detail="Class is full")

    new_booking = models.Booking(
        user_id=current_user.id,
        class_id=fitness_class.id
    )
    
    fitness_class.available_slots -= 1
    
    db.add(new_booking)
    db.commit()
    
    return {"message": "Booking confirmed", "class": fitness_class.name, "slots_left": fitness_class.available_slots}

@app.get("/bookings")
def get_my_bookings(
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    bookings = db.query(models.Booking).filter(models.Booking.user_id == current_user.id).all()
    
    results = []
    for booking in bookings:
        results.append({
            "booking_id": booking.id,
            "class_name": booking.fitness_class.name,
            "time": booking.fitness_class.date_time,
            "instructor": booking.fitness_class.instructor
        })
    
    return results