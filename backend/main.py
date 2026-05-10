from fastapi import Depends, FastAPI
from models.product import Product
from db import SessionLocal, engine
import dbmodels
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Enable CORS
origins = [
    "http://localhost:5173",
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

dbmodels.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "aushad"

products = [
    Product(id= 1, name= "sBUSAtr", description= 'tDESCRr', price= 12, quantity= 1),
    Product(id= 2, name= "ahmad", description= 'desc', price= 12, quantity= 51),
]

def get_db():
    dbs = SessionLocal()
    try:
        yield dbs
    finally:    
        dbs.close()

def db_init():
    dbs = SessionLocal()
    count = dbs.query(dbmodels.Product).count()
    if(count == 0):

        for product in products:
            dbs.add(dbmodels.Product(**product.model_dump()))

    dbs.commit() 

db_init()       

@app.get("/products")
def get_all_product(dbs: Session = Depends(get_db)):
    db_products = dbs.query(dbmodels.Product).all()
    return db_products


@app.get("/product/{id}")
def get_product_by_id(id: int, dbs: Session = Depends(get_db)):
    db_product_u = dbs.query(dbmodels.Product).filter(dbmodels.Product.id == id).first()
    if db_product_u:
        return db_product_u

    return 'product not fount'


@app.post('/product')
def add_product(product: Product, dbs: Session = Depends(get_db)):
    dbs.add(dbmodels.Product(**product.model_dump()))
    dbs.commit()
    return product


@app.put("/update")
def update_product(id: int, product: Product, dbs: Session = Depends(get_db)):
    db_product_u = dbs.query(dbmodels.Product).filter(dbmodels.Product.id == id).first()
    if db_product_u:
        db_product_u.name = product.name
        db_product_u.description = product.description
        db_product_u.price = product.price
        db_product_u.quantity = product.quantity
        dbs.commit()
        return "updated"
    else:
        return "product not foun"


@app.delete("/product-delete")
def delete_product(id: int, dbs: Session = Depends(get_db)):
    db_product_u = dbs.query(dbmodels.Product).filter(dbmodels.Product.id == id).first()
    if db_product_u:
        dbs.delete(db_product_u)
        dbs.commit()
        return "deleted"
    else:
        return "product not foun"
