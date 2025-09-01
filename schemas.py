# Add Pydantic schemas here that you'll use in your routes / endpoints
# Pydantic schemas are used to validate data that you receive, or to make sure that whatever data
# you send back to the client follows a certain structure

from pydantic import BaseModel, Field
from datetime import date
from enum import Enum


class UserIn(BaseModel):
    first_name: str
    last_name: str
    email: str
    phone_nr: int
    created_at: date
    user_type_id: int


class ListingStatus(str, Enum):
    active = "active"
    pending = "pending"
    sold = "sold"


class ListingIn(BaseModel):
    title: str
    description: str
    price: float
    price_per_square: float
    year_built: date
    nr_of_rooms: float
    property_area: int
    newly_constructed: bool
    listing_data: date
    availibility_date: date
    number_of_views: int
    status: ListingStatus = ListingStatus.pending
    floors: int
    condominium_association: str
    monthly_rent: int
    viewing_date: date
    property_category_id: int
    address_id: int
    realtor_user_id: int
    user_id: int


class RealtorUsersIn(BaseModel):
    first_name: str
    last_name: str
    description: str
    email: str
    phone_nr: int
    licence_number: int
    total_rating: float
    final_price_median: float
    created_at: date
    review_id: int
    agnecy_id: int


class SearchInListing(BaseModel):
    min_price: float
    max_price: float
    min_rooms: float
    max_rooms: float


class AddFavorite(BaseModel):
    user_id: int
    listing_id: int
