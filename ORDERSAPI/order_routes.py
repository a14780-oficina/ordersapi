from fastapi import APIRouter, Depends, HTTPException
from flask import session 
from models import Order, db
from sqlalchemy.orm import Session
from dependencies import get_session    
from schemas import OrderSchema

orders_router = APIRouter(prefix="/orders", tags=["orders"])

@orders_router.get("/") #http://127.0.0.1:8000/orders/
async def index():
    return {"message": "Orders router begins here"}

@orders_router.post("/register_order") #http://127.0.0.1:8000/orders/register_order
async def register_order(o: OrderSchema, session = Depends(get_session)):
    new_order = Order(o.user_id)
    session.add(new_order)
    session.commit()
    return {"message": "Order created with success"}, 200 