from typing import Any
from db_setup import get_connection
from fastapi import FastAPI, HTTPException, status, Depends
from schemas import (
    UserIn,
    ListingIn,
    RealtorUsersIn,
    SearchInListing,
    AddFavorite,
)
from exceptions import (
    UserNotFoundError,
    EmailInUseError,
    ListingNotFoundError,
    RealtorLicenceNrError,
    RealtorUserNotFoundError,
)
from db import (
    create_user_db,
    get_user_db,
    list_users_db,
    delete_user_db,
    update_user_db,
    create_house_listing_db,
    list_house_listing_db,
    get_listing_db,
    delete_listing_db,
    update_listing_db,
    create_realtor_user_db,
    delete_realtor_db,
    get_realtor_user_db,
    list_realtor_users_db,
    update_realtor_db,
    search_listings_db,
    add_favorite_listing_db,
)


app = FastAPI()


@app.post("/create_user", status_code=status.HTTP_201_CREATED)
def create_user(user: UserIn, con: Any = Depends(get_connection)):
    try:
        result = create_user_db(
            con,
            user.first_name,
            user.last_name,
            user.email,
            user.phone_nr,
            user.created_at,
            user.user_type_id)
        if result:
            return {"message": f"User created successfully with id: {result['id']}"}
    except EmailInUseError as e:
        raise HTTPException(
            detail=str(e), status_code=status.HTTP_400_BAD_REQUEST
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.get("/get_user/{users_id}")
def get_user(users_id: int):
    con = get_connection()
    try:
        result = get_user_db(con, users_id)
        return result
    except UserNotFoundError as e:
        raise HTTPException(detail=str(e),
                            status_code=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.get("/all_users", status_code=status.HTTP_200_OK)
def get_all_users():
    con = get_connection()
    return list_users_db(con)


@app.delete("/delete_user/{user_id}", status_code=status.HTTP_200_OK)
def delete_user(user_id: int, con: Any = Depends(get_connection)):
    try:
        result = delete_user_db(con, id=user_id)
        return {"message": f"User with ID: {result['id']} has deleted"}
    except UserNotFoundError as e:
        raise HTTPException(
            detail=str(e), status_code=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.put("/update_user/{user_id}", status_code=status.HTTP_200_OK)
def update_user(user_id: int, user: UserIn, con: Any = Depends(get_connection)):
    try:
        result = update_user_db(
            con,
            id=user_id,
            first_name=user.first_name,
            last_name=user.last_name,
            email=user.email,
            phone_nr=user.phone_nr,
            created_at=user.created_at,
            user_type_id=user.user_type_id
        )
        if result:
            return {"message": f"User with ID: {result['id']} updated successfully"}
    except EmailInUseError as e:
        raise HTTPException(
            detail=str(e), status_code=status.HTTP_400_BAD_REQUEST
        )
    except UserNotFoundError as e:
        raise HTTPException(
            detail=str(e), status_code=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.post("/create_house_listing", status_code=status.HTTP_201_CREATED)
def create_house_listing(listing: ListingIn, con: Any = Depends(get_connection)):
    try:
        result = create_house_listing_db(
            con,
            listing.title,
            listing.description,
            listing.price,
            listing.price_per_square,
            listing.year_built,
            listing.nr_of_rooms,
            listing.property_area,
            listing.newly_constructed,
            listing.listing_data,
            listing.availibility_date,
            listing.number_of_views,
            listing.status.value,
            listing.floors,
            listing.condominium_association,
            listing.monthly_rent,
            listing.viewing_date,
            listing.property_category_id,
            listing.address_id,
            listing.realtor_user_id,
            listing.user_id
        )
        if result:
            return {"message": f"House listing created successfully with id: {result['id']}"}
    except EmailInUseError as e:
        raise HTTPException(
            detail=str(e), status_code=status.HTTP_400_BAD_REQUEST
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.get("/all_house_listings", status_code=status.HTTP_200_OK)
def get_all_listings():
    con = get_connection()
    return list_house_listing_db(con)


@app.get("/get_house_listing/{listing_id}")
def get_listing(listing_id: int):
    con = get_connection()
    try:
        result = get_listing_db(con, listing_id)
        return result
    except ListingNotFoundError as e:
        raise HTTPException(detail=str(e),
                            status_code=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.delete("/delete_house_listing/{listing_id}", status_code=status.HTTP_200_OK)
def delete_user(listing_id: int, con: Any = Depends(get_connection)):
    try:
        result = delete_listing_db(con, id=listing_id)
        return {"message": f"House listing with ID: {result['id']} has deleted"}
    except ListingNotFoundError as e:
        raise HTTPException(
            detail=str(e), status_code=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.put("/update_house_listing/{listing_id}", status_code=status.HTTP_200_OK)
def update_listing(listing_id: int, listing: ListingIn, con: Any = Depends(get_connection)):
    try:
        result = update_listing_db(
            con,
            id=listing_id,
            title=listing.title,
            description=listing.description,
            price=listing.price,
            price_per_square=listing.price_per_square,
            year_built=listing.year_built,
            nr_of_rooms=listing.nr_of_rooms,
            property_area=listing.property_area,
            newly_constructed=listing.newly_constructed,
            listing_data=listing.listing_data,
            availibility_date=listing.availibility_date,
            number_of_views=listing.number_of_views,
            status=listing.status,
            floors=listing.floors,
            condominium_association=listing.condominium_association,
            monthly_rent=listing.monthly_rent,
            viewing_date=listing.viewing_date,
            property_category_id=listing.property_category_id,
            address_id=listing.address_id,
            realtor_user_id=listing.realtor_user_id,
            user_id=listing.user_id
        )
        if result:
            return {"message": f"Listing with ID: {result['id']} updated successfully"}
    except ListingNotFoundError as e:
        raise HTTPException(
            detail=str(e), status_code=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.post("/create_realtor_user", status_code=status.HTTP_201_CREATED)
def create_realtor_user(realtor: RealtorUsersIn, con: Any = Depends(get_connection)):
    try:
        result = create_realtor_user_db(con, realtor.first_name, realtor.last_name, realtor.description, realtor.email,
                                        realtor.phone_nr, realtor.licence_number,
                                        realtor.total_rating, realtor.final_price_median, realtor.created_at, realtor.review_id,
                                        realtor.agnecy_id,
                                        )
        if result:
            return {"message": f"User created successfully with id: {result['id']}"}
    except EmailInUseError as e:
        raise HTTPException(
            detail=str(e), status_code=status.HTTP_400_BAD_REQUEST
        )
    except RealtorLicenceNrError as e:
        raise HTTPException(
            detail=str(e), status_code=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.get("/get_realtor_user/{users_id}")
def get_realtor_user(users_id: int):
    con = get_connection()
    try:
        result = get_realtor_user_db(con, users_id)
        return result
    except RealtorUserNotFoundError as e:
        raise HTTPException(detail=str(e),
                            status_code=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.get("/all_realtor_users", status_code=status.HTTP_200_OK)
def get_all_realtor_users():
    con = get_connection()
    return list_realtor_users_db(con)


@app.delete("/delete_realtor_user/{realtor_id}", status_code=status.HTTP_200_OK)
def delete_user(realtor_id: int, con: Any = Depends(get_connection)):
    try:
        result = delete_realtor_db(con, id=realtor_id)
        return {"message": f"Realtor user with ID: {result['id']} has deleted"}
    except RealtorLicenceNrError as e:
        raise HTTPException(
            detail=str(e), status_code=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.put("/update_realtor_user/{realtor_id}", status_code=status.HTTP_200_OK)
def update_listing(realtor_id: int, realtor: RealtorUsersIn, con: Any = Depends(get_connection)):
    try:
        result = update_realtor_db(
            con,
            id=realtor_id,
            first_name=realtor.first_name,
            last_name=realtor.last_name,
            description=realtor.description,
            email=realtor.description,
            phone_nr=realtor.phone_nr,
            licence_number=realtor.licence_number,
            total_rating=realtor.total_rating,
            final_price_median=realtor.final_price_median,
            created_at=realtor.created_at,
            review_id=realtor.review_id,
            agnecy_id=realtor.agnecy_id,
        )
        if result:
            return {"message": f"Realtor user with ID: {result['id']} updated successfully"}
    except RealtorLicenceNrError as e:
        raise HTTPException(
            detail=str(e), status_code=status.HTTP_404_NOT_FOUND
        )
    except EmailInUseError as e:
        raise HTTPException(
            detail=str(e), status_code=status.HTTP_404_NOT_FOUND
        )
    except RealtorUserNotFoundError as e:
        raise HTTPException(
            detail=str(e), status_code=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@app.get("/search_listings", status_code=status.HTTP_200_OK)
def search_listings(filter: SearchInListing, con: Any = Depends(get_connection)):
    try:
        result = search_listings_db(
            con,
            min_price=filter.min_price,
            max_price=filter.max_price,
            min_rooms=filter.min_rooms,
            max_rooms=filter.max_rooms
        )
        if result:
            return result

    except ListingNotFoundError as e:
        raise HTTPException(
            detail=str(e), status_code=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.post("/favorite_listing", status_code=status.HTTP_201_CREATED)
def favorite_listing(
    favorite: AddFavorite, con: Any = Depends(get_connection)
):
    try:
        result = add_favorite_listing_db(
            con, favorite.user_id, favorite.listing_id)
        if result:
            return {"message": f"Listing added to favorites"}
    except UserNotFoundError as e:
        raise HTTPException(detail=str(
            e), status_code=status.HTTP_404_NOT_FOUND)
    except ListingNotFoundError as e:
        raise HTTPException(detail=str(
            e), status_code=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
