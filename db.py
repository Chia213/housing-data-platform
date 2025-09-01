from psycopg2.extras import RealDictCursor
from datetime import date
from exceptions import (
    UserNotFoundError,
    EmailInUseError,
    ListingNotFoundError,
    RealtorUserNotFoundError,
    RealtorLicenceNrError,
)


def create_user_db(con, first_name: str, last_name: str, email: str, phone_nr: int, created_at: date, user_type_id: int):
    with con:
        with con.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                "SELECT id FROM users WHERE email = %s",
                (email,),
            )
            existing_user = cursor.fetchone()
            if existing_user:
                raise EmailInUseError(
                    "Email already in use by another user, try again!"
                )

            cursor.execute(
                """
                INSERT INTO users(first_name, last_name, email, phone_nr, created_at, user_type_id)
                VALUES(%s, %s, %s, %s, %s, %s)
                RETURNING id
                """,
                (first_name, last_name, email, phone_nr, created_at, user_type_id,),
            )
            result = cursor.fetchone()
            if result:
                return result


def get_user_db(con, id: int):
    with con:
        with con.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute("""
                           SELECT * FROM users
                           WHERE id = %s
                            """, (id,))
            result = cursor.fetchone()
            if result:
                return result
            raise UserNotFoundError("User not found, try again!")


def list_users_db(con):
    with con:
        with con.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                SELECT * FROM users;
                """
            )
            result = cursor.fetchall()
            return result


def delete_user_db(con, id: int):
    with con:
        with con.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                DELETE FROM users
                WHERE id = %s
                RETURNING id;
                """,
                (id,),
            )
            result = cursor.fetchone()
            if result:
                return result
            raise UserNotFoundError("User not found, try again!")


def update_user_db(con, id: int, first_name: str, last_name: str, email: str, phone_nr: int, created_at: date, user_type_id: int):
    with con:
        with con.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                "SELECT id FROM users WHERE email = %s",
                (email,),
            )
            existing_user = cursor.fetchone()
            if existing_user:
                raise EmailInUseError(
                    "Email already in use by another user, try again!")

            cursor.execute(
                """
                UPDATE users
                SET first_name = %s,
                    last_name = %s,
                    email = %s,
                    phone_nr = %s,
                    created_at = %s,
                    user_type_id = %s
                WHERE id = %s
                RETURNING id;
                """,
                (first_name, last_name, email, phone_nr,
                 created_at, user_type_id, id),
            )
            result = cursor.fetchone()
            if result:
                return result
            raise UserNotFoundError("User not found, try again!")


def create_house_listing_db(
        con, title: str, description: str, price: float, price_per_square: int,
        year_built: date, nr_of_rooms: float, property_area: int, newly_constructed: bool,
        listing_data: date, availibility_date: date, number_of_views: int, status: str,
        floors: int, condominium_association: str, monthly_rent: int, viewing_date: date, property_category_id: int, address_id: int, realtor_user_id: int, user_id: int
):
    with con:
        with con.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                INSERT INTO house_listings(
                title, description, price, price_per_square, 
                year_built, nr_of_rooms, property_area, newly_constructed,
                listing_data, availibility_date, number_of_views, status,
                floors, condominium_association, monthly_rent, viewing_date, property_category_id, address_id, realtor_user_id, user_id
                )

                VALUES(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                RETURNING id
                """, (
                    title, description, price, price_per_square,
                    year_built, nr_of_rooms, property_area, newly_constructed,
                    listing_data, availibility_date, number_of_views, status,
                    floors, condominium_association, monthly_rent, viewing_date, property_category_id, address_id, realtor_user_id, user_id,
                ),
            )
            result = cursor.fetchone()
            if result:
                return result


def list_house_listing_db(con):
    with con:
        with con.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                SELECT * FROM house_listings;
                """
            )
            result = cursor.fetchall()
            return result


def get_listing_db(con, id: int):
    with con:
        with con.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute("""
                           SELECT * FROM house_listings
                           WHERE id = %s
                            """, (id,))
            result = cursor.fetchone()
            if result:
                return result
            raise ListingNotFoundError("Listing not found, try again!")


def delete_listing_db(con, id: int):
    with con:
        with con.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                DELETE FROM house_listings
                WHERE id = %s
                RETURNING id;
                """,
                (id,),
            )
            result = cursor.fetchone()
            if result:
                return result
            raise ListingNotFoundError("Listing not found, try again!")


def update_listing_db(
        con, id: int, title: str, description: str, price: float, price_per_square: int,
        year_built: date, nr_of_rooms: float, property_area: int, newly_constructed: bool,
        listing_data: date, availibility_date: date, number_of_views: int, status: str,
        floors: int, condominium_association: str, monthly_rent: int, viewing_date: date,
        property_category_id: int, address_id: int, realtor_user_id: int, user_id: int
):
    with con:
        with con.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                UPDATE house_listings
                SET title = %s, 
                description = %s,
                price = %s, 
                price_per_square = %s, 
                year_built = %s,
                nr_of_rooms = %s, 
                property_area = %s, 
                newly_constructed = %s,
                listing_data = %s, 
                availibility_date = %s, 
                number_of_views = %s, 
                status = %s,
                floors = %s, 
                condominium_association = %s, 
                monthly_rent = %s, 
                viewing_date = %s, 
                property_category_id = %s, 
                address_id = %s,
                realtor_user_id = %s,
                user_id = %s
            WHERE id = %s
            RETURNING id;
                """,
                (title, description, price, price_per_square,
                 year_built, nr_of_rooms, property_area, newly_constructed,
                 listing_data, availibility_date, number_of_views, status,
                 floors, condominium_association, monthly_rent, viewing_date,
                 property_category_id, address_id, realtor_user_id, user_id, id
                 ),
            )
            result = cursor.fetchone()
            if result:
                return result
            raise ListingNotFoundError("House listing not found, try again!")


def create_realtor_user_db(
        con, first_name: str, last_name: str, description: str,
        email: str, phone_nr: int, licence_number: int, total_rating: float,
        final_price_median: float, created_at: date, review_id: int, agnecy_id: int
):
    with con:
        with con.cursor(cursor_factory=RealDictCursor) as cursor:
            # Kontrollera om e-posten redan existerar
            cursor.execute(
                "SELECT id FROM realtor_users WHERE email = %s",
                (email,),
            )
            existing_user = cursor.fetchone()
            if existing_user:
                raise EmailInUseError(
                    "Email already in use by another user, try again!"
                )

            # Check if the licence number already exists
            cursor.execute(
                "SELECT id FROM realtor_users WHERE licence_number = %s",
                (licence_number,),
            )
            existing_licence_number = cursor.fetchone()
            if existing_licence_number:
                raise RealtorLicenceNrError(
                    "Licence number already in use by another user, try again!"
                )

            cursor.execute(
                """
                INSERT INTO realtor_users(first_name, last_name, description, 
                email, phone_nr, licence_number, total_rating, final_price_median, 
                created_at, review_id, agnecy_id)
                VALUES(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                RETURNING id
                """,
                (first_name, last_name, description, email, phone_nr,
                 licence_number, total_rating, final_price_median, created_at, review_id, agnecy_id,),
            )
            result = cursor.fetchone()
            if result:
                return result


def get_realtor_user_db(con, id: int):
    with con:
        with con.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute("""
                           SELECT * FROM realtor_users
                           WHERE id = %s
                            """, (id,))
            result = cursor.fetchone()
            if result:
                return result
            raise RealtorUserNotFoundError(
                "Realtor user not found, try again!")


def list_realtor_users_db(con):
    with con:
        with con.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                SELECT * FROM realtor_users;
                """
            )
            result = cursor.fetchall()
            return result


def delete_realtor_db(con, id: int):
    with con:
        with con.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                DELETE FROM realtor_users
                WHERE id = %s
                RETURNING id;
                """,
                (id,),
            )
            result = cursor.fetchone()
            if result:
                return result
            raise RealtorUserNotFoundError(
                "Realtor user not found, try again!")


def update_realtor_db(
        con, id: int, first_name: str, last_name: str, description: str, email: str, phone_nr: int,
        licence_number: int, total_rating: float, final_price_median: float, created_at: date,
        review_id: int, agnecy_id: int
):
    with con:
        with con.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                "SELECT id FROM users WHERE email = %s",
                (email,),
            )
            existing_user = cursor.fetchone()
            if existing_user:
                raise EmailInUseError(
                    "Email already in use by another user, try again!")

            cursor.execute(
                "SELECT id FROM realtor_users WHERE licence_number = %s",
                (licence_number,),
            )
            existing_licence_number = cursor.fetchone()
            if existing_licence_number:
                raise RealtorLicenceNrError(
                    "Licence number already in use by another user, try again!"
                )

            cursor.execute(
                """
                UPDATE realtor_users
                SET first_name = %s, 
                last_name = %s,
                description = %s, 
                email = %s, 
                phone_nr = %s,
                licence_number = %s, 
                total_rating = %s, 
                final_price_median = %s,
                created_at = %s, 
                review_id = %s, 
                agnecy_id = %s
            WHERE id = %s
            RETURNING id;
                """,
                (first_name, last_name, description, email,
                 phone_nr, licence_number, total_rating, final_price_median,
                 created_at, review_id, agnecy_id, id,
                 ),
            )
            result = cursor.fetchone()
            if result:
                return result
            raise RealtorUserNotFoundError(
                "Realtor user not found, try again!")


def search_listings_db(con, min_price: float, max_price: float, min_rooms: float, max_rooms: float):
    with con:
        with con.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                SELECT * FROM house_listings
                WHERE price BETWEEN %s AND %s
                AND nr_of_rooms BETWEEN %s AND %s
                ORDER BY price ASC;
                """,
                (min_price, max_price, min_rooms, max_rooms),
            )
            result = cursor.fetchall()
            if result:
                return result
            raise ListingNotFoundError("Listing not found, try again")


def add_favorite_listing_db(con, user_id: int, listing_id: int):
    with con:
        with con.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute("SELECT id FROM users WHERE id = %s", (user_id,))
            if not cursor.fetchone():
                raise UserNotFoundError("User not found, try again!")

            cursor.execute(
                "SELECT id FROM house_listings WHERE id = %s", (listing_id,))
            if not cursor.fetchone():
                raise ListingNotFoundError("Listing not found, try again!")

            cursor.execute(
                """
                INSERT INTO user_house_listing_favorite(user_id, house_listing_id)
                VALUES (%s, %s)
                RETURNING id;
                """,
                (user_id, listing_id),
            )
            return cursor.fetchone()


"""
This file is responsible for making database queries, which your fastapi endpoints/routes can use.
The reason we split them up is to avoid clutter in the endpoints, so that the endpoints might focus on other tasks 

- Try to return results with cursor.fetchall() or cursor.fetchone() when possible
- Make sure you always give the user response if something went right or wrong, sometimes 
you might need to use the RETURNING keyword to garantuee that something went right / wrong
e.g when making DELETE or UPDATE queries
- No need to use a class here
- Try to raise exceptions to make them more reusable and work a lot with returns
- You will need to decide which parameters each function should receive. All functions 
start with a connection parameter.
- Below, a few inspirational functions exist - feel free to completely ignore how they are structured
- E.g, if you decide to use psycopg3, you'd be able to directly use pydantic models with the cursor, these examples are however using psycopg2 and RealDictCursor
"""
