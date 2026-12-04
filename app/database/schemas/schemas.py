import uuid
from datetime import datetime
from decimal import Decimal
from typing import List, Optional

from pydantic import BaseModel, EmailStr, ConfigDict, Field
from sqlalchemy import Boolean, Uuid

from app.database.models.models import Customer


class User(BaseModel):
    username:str
    email:EmailStr
    password:str


class UserCreation(BaseModel):
    username:str
    email:EmailStr
    password:str
    role_id:int

class UserLogin(BaseModel):
    email:EmailStr
    password:str




class Role(BaseModel):
    id:int
    role_name:str
    created_at:datetime

class RoleCreation(BaseModel):
    role_name:str
    pages:List[int]

class PageCreation(BaseModel):
    page_name:str
    page_path:str


# doit faire une refactorisation ici peut etre plutard
class RoleData(BaseModel):
    id: int
    role_name: str
    pages: List[PageCreation]






class UserData(BaseModel):
    id:int
    username:str
    email:str
    role:RoleData


class RoleName(BaseModel):
    role_name:str


class UserInfo(BaseModel):
    id:int
    username:str
    email:str
    active:bool
    role:RoleName
    created_at:datetime

class UserStatus(BaseModel):
    user_id:int

class Page(BaseModel):
    id:int
    page_name:str
    page_path:str
    created_at:datetime




class CustomerCreation(BaseModel):
    client_name: str
    # phone: Decimal
    picture_url: str
    email: EmailStr



class CustomerNotes(BaseModel):
    notes: Optional[str] = ''


class Shop(BaseModel):
    shop_name:str
    devise:str
    tva:int
    id: uuid.UUID


class ShopCreate(BaseModel):
    shop_name:str
    devise:str
    tva:int 


class Category(BaseModel):
    id:int
    category_name:str
    created_at: datetime


class CategoryCreate(BaseModel):
    category_name:str


class Genre(BaseModel):
    id:int
    genre_name:str
    created_at: datetime


class GenreCreate(BaseModel):
    genre_name:str


class Size(BaseModel):
    id:int
    size_name: str
    created_at:datetime


class Color(BaseModel):
    id:int
    color_name: str
    hex:str
    created_at:datetime


class SizeCreate(BaseModel):
    size_name:str


class StockCreate(BaseModel):
    size_id:int
    color_id:int
    product_id:int
    count:int

class StockView(StockCreate):
    pass

class StockAdd(BaseModel):
    size_id: int
    color_id: int
    count: int


class ProductsSizes(BaseModel):
    product_id:int
    size_id:int
    color_id:int


class ProductsColors(BaseModel):
    product_id:int
    color_id:int


class ColorCreate(BaseModel):
    color_name:str
    hex:str


class ProductCreate(BaseModel):
    brand:str
    category_id:int
    genre_id:int
    description:str
    price:int
    min_stock:int


class Variants(BaseModel):
    color_id:int
    size_id:int
    stock:int


class VariantsEdit(BaseModel):
    color_id:int
    size_id:int
    count:int


class Product(BaseModel):
    id:str
    brand:str
    description:str
    price:int
    is_new:bool
    image_url:str
    code:str
    is_available:bool
    colors:List[Color]
    sizes:List[Size]
    min_stock:int
    stocks: List[StockView]


class ProductEdit(BaseModel):
    id:int
    brand:str
    description:str
    price:int
    is_new:bool
    image_url:str
    is_available:bool
    genre_id:int
    purchase_price:int
    min_stock:int


class ProductShow(BaseModel):
    pass


class AddSStock(BaseModel):
    id:int
    variants:str


class UpdateProduct(BaseModel):
    brand:str
    description:str
    price:int
    is_new:bool
    image_url:str
    is_available:bool
    genre_id:int
    purchase_price:int
    min_stock: int



class Tags(BaseModel):
    tag_name:str
    quantity:int

class SupplierCreate(BaseModel):
    supplier_name:Optional[str]="None"
    company:str
    email:Optional[str]="None"
    tel: Optional[int]="000000"


class SupplierShow(BaseModel):
    id:int
    supplier_name:str
    company:str
    email:str
    tel: int


class SupplierEdit(BaseModel):
    supplier_name:str
    company:str
    email:str
    tel:int


class PortfolioCreate(BaseModel):
    portfolio_name: str


class PortfolioView(BaseModel):
    id:int
    portfolio_name:str
    balance:int


class StockMouvementCreate(BaseModel):
    quantity:int
    supplier_id:int
    unit_cost:int
    size_id:int
    color_id:int
    product_id:int
    portfolio_id:int
    received_at:datetime


class ColorName(BaseModel):
    color_name:str


class SupplierName(BaseModel):
    supplier_name:str


class SizeName(BaseModel):
    size_name:str


class PortfolioName(BaseModel):
    portfolio_name:str


class ProductName(BaseModel):
    brand:str


class  StockMouvementShow(BaseModel):
    supplier:SupplierName
    # color:ColorName
    # size:SizeName
    portfolio:PortfolioName
    product:ProductName
    received_at:datetime
    unit_cost: int
    total_cost:int
    quantity:int
    created_at:datetime


class TransactionCreation(BaseModel):

    p_from:int
    p_to:int
    amount:int
    motif:str
    date:str


class TransactionHistory(BaseModel):
    id:int
    p_from:int
    p_to:int
    amount:int
    motif:str
    date:str
    portfolio_from: PortfolioView
    portfolio_to: PortfolioView
    created_at:datetime


class PortfolioSupply(BaseModel):
    portfolio_id:int
    amount:int
    date: str


class PortfolioSupplyHistoryCreation(BaseModel):
    amount:int
    portfolio_id:int
    date:str



class InvoiceItem(BaseModel):
    # invoice_id :int
    product_id : uuid.UUID
    color_id :int
    size_id :int
    color_name : str
    size_name : str
    unit_price : int
    total_cost :int
    product_name : str
    quantity: int

class InvoiceItemView(BaseModel):
    invoice_id :int
    product_id : uuid.UUID
    color_id :int
    size_id :int
    color_name : str
    size_name : str
    unit_price : int
    total_cost :int
    product_name : str
    quantity: int


class  InvoiceCreation(BaseModel):
    user_id :int
    amount :int
    discount:int
    portfolio_id:int
    # final_amount : int
    customer_name: str
    customer_id : Optional[int]=None
    payed : int
    due_date:Optional[str]=""
    sell_type:str
    products: str


class InvoicesView(BaseModel):
    id:int
    user_id: int
    amount: int
    discount: int
    final_amount : int
    customer_name: str
    customer_id: Optional[int] = None
    payed: int
    due_date: Optional[str] = ""
    sell_type: str
    created_at:datetime
    payement_type:PortfolioView
    items: List[InvoiceItemView]


class DepensesView(BaseModel):
    id:int
    amount:int
    created_at:datetime
    description: str
    portfolio:PortfolioView
    user:UserInfo


class DepenseCreation(BaseModel):

    user_id:int
    amount:int
    portfolio_id:int
    description:str
    created_at: datetime



class CustomerView(BaseModel):
    id:int
    client_name:str
    phone:Optional[str]
    picture_url:str
    email:str
    created_at:datetime


class TagView(BaseModel):
    id:int
    tag_name:str
    quantity:int


class ImageView(BaseModel):
    image_url:str
    id:int



class ProductView(BaseModel):
    id: uuid.UUID
    brand: str
    description: str
    price: float
    stock: int
    min_stock: int
    category_id: int
    last_price: float
    status: str
    tags: List[TagView]
    images: List[ImageView]
    created_at: datetime



class Stock(BaseModel):
    stock:int



class ContentBase(BaseModel):
    surtitre: str = Field(min_length=1)
    titre_principale: str = Field(min_length=1)
    deck: str = Field(min_length=1)
    recit_narratif: str = Field(min_length=1)
    note_territoir: str = ""          # optionnel côté formulaire
    message_annonce: str = Field(min_length=1)
    text_bouton_action: str = Field(min_length=1)
    kicker: str = Field(min_length=1)
    accroche: str = Field(min_length=1)
    sous_titre: str = Field(min_length=1)
    num_whatsapp: str = Field(min_length=1)
    email: EmailStr                   # nécessite: pip install email-validator
    ville: str = Field(min_length=1)


class ContentCreate(ContentBase):
    pass


class ContentUpdate(ContentBase):
    pass


class ContentOut(ContentBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


# liste des artiles dans les commandes
class OrderItemCreation(BaseModel):
    item_id:uuid.UUID
    item_name:str
    quantity:int
    tag:Optional[str]
    product_id:uuid.UUID


class OrderItemView(BaseModel):
    item_name:str
    quantity:int
    tag:Optional[str]


# commandes
class OrderCreation(BaseModel):
    customer_name:str
    city:str
    description:str
    phone:str
    localisation:str
    total_purchase:int
    email:EmailStr
    type:str
    items:str


class OrderView(BaseModel):
    id:int
    city:str
    customer_name:str
    localisation:str
    total_purchase:int
    phone:str
    status:str
    code:str
    description:str
    customer:CustomerView
    items: List[OrderItemView]
    created_at:datetime


class StatusUpdate(BaseModel):
    status:str

class Type(BaseModel):
    id:uuid.UUID
    type_name:str
    price:int
    stock:int
    description:str
    image_url:str
    created_at:datetime

class Artisanat(BaseModel):
    id : uuid.UUID
    art_name:str
    description:str
    image_url:str
    status:bool
    types: List[Type|None]
    created_at:datetime
