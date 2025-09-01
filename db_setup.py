import os
import psycopg2
from dotenv import load_dotenv

load_dotenv(override=True)

DATABASE = os.getenv("DATABASE")
PASSWORD = os.getenv("PASSWORD")


def get_connection():
    return psycopg2.connect(
        dbname=DATABASE,
        user="postgres",
        password=PASSWORD,
        host="localhost",
        port="5432",
    )


def create_tables():
    """
    A function to create the necessary tables for the project.
    """

    con = get_connection()

    create_property_categorys_query = """
    CREATE TABLE IF NOT EXISTS property_categorys(
        id BIGSERIAL PRIMARY KEY,
        name VARCHAR(200) NOT NULL
    )
    """

    create_cities_query = """
    CREATE TABLE IF NOT EXISTS cities(
        id BIGSERIAL PRIMARY KEY,
        name VARCHAR(200) NOT NULL
    )
    """

    create_municipality_query = """
    CREATE TABLE IF NOT EXISTS municipality(
        id BIGSERIAL PRIMARY KEY,
        name VARCHAR(200) NOT NULL,
        city_id BIGINT NOT NULL REFERENCES cities(id)
    )
    """

    create_area_query = """
    CREATE TABLE IF NOT EXISTS area(
        id BIGSERIAL PRIMARY KEY,
        name VARCHAR(200) NOT NULL,
        municipality_id BIGINT NOT NULL REFERENCES municipality(id)
    )
    """

    create_address_query = """
    CREATE TABLE IF NOT EXISTS address(
        id BIGSERIAL PRIMARY KEY,
        street VARCHAR(200) NOT NULL,
        zipcode BIGINT NOT NULL,
        country VARCHAR(200) DEFAULT 'sweden',
        area_id BIGINT NOT NULL REFERENCES area(id)
    )
    """

    create_type_status = """
    CREATE TYPE status_enum AS ENUM (
        'active', 
        'pending', 
        'sold'
        )
        """

    create_house_listings_query = """
    CREATE TABLE IF NOT EXISTS house_listings(
        id BIGSERIAL PRIMARY KEY,
        title VARCHAR(200) NOT NULL,
        description TEXT NOT NULL,
        price BIGINT NOT NULL,
        price_per_square int NOT NULL,
        year_built DATE NOT NULL,
        nr_of_rooms DECIMAL NOT NULL,
        property_area int NOT NULL,
        newly_constructed BOOLEAN NOT NULL,
        listing_data timestamptz DEFAULT CURRENT_TIMESTAMP NOT NULL, 
        availibility_date DATE NOT NULL,
        number_of_views BIGINT NOT NULL,
        status status_enum NOT NULL DEFAULT 'pending',
        floors INT NOT NULL,
        condominium_association VARCHAR(200) NOT NULL,
        monthly_rent INT NOT NULL,
        viewing_date date NOT NULL,
        property_category_id BIGINT NOT NULL REFERENCES property_categorys(id),
        address_id BIGINT NOT NULL REFERENCES address(id), 
        realtor_user_id BIGINT NOT NULL REFERENCES realtor_users(id),
        user_id BIGINT NOT NULL REFERENCES users(id)
    )
    """

    create_images_query = """
    CREATE TABLE IF NOT EXISTS images(
        id BIGSERIAL PRIMARY KEY,
        url VARCHAR(200) NOT NULL,
        caption VARCHAR(200) NOT NULL,
        created_at timestamptz DEFAULT CURRENT_TIMESTAMP NOT NULL,
        house_listing_id BIGINT NOT NULL REFERENCES house_listings(id)
    )
    """

    create_key_words_query = """
    CREATE TABLE IF NOT EXISTS key_words(
        id BIGSERIAL PRIMARY KEY,
        key_word VARCHAR(200) NOT NULL
    )
    """

    create_key_words_listings_query = """
    CREATE TABLE IF NOT EXISTS key_words_listings(
        id BIGSERIAL PRIMARY KEY,
        key_word_id BIGINT NOT NULL REFERENCES key_words(id),
        house_listing_id BIGINT NOT NULL REFERENCES house_listings(id)
    )
    """

    create_user_type_query = """
    CREATE TABLE IF NOT EXISTS user_type(
        id BIGSERIAL PRIMARY KEY,
        name VARCHAR(200) NOT NULL,
        description text NOT NULL
    )
    """

    create_useres_query = """
    CREATE TABLE IF NOT EXISTS users(
        id BIGSERIAL PRIMARY KEY,
        first_name VARCHAR(200) NOT NULL,
        last_name VARCHAR(200) NOT NULL,
        email VARCHAR(200) NOT NULL UNIQUE,
        phone_nr BIGINT NOT NULL,
        created_at timestamptz DEFAULT CURRENT_TIMESTAMP NOT NULL,
        user_type_id int NOT NULL REFERENCES user_type(id)  
    )
    """

    create_bids_query = """
    CREATE TABLE IF NOT EXISTS bids(
        id BIGSERIAL PRIMARY KEY,
        amount DECIMAL(15, 2),
        created_at timestamptz DEFAULT CURRENT_TIMESTAMP NOT NULL,
        user_id BIGINT NOT NULL REFERENCES users(id),
        house_listing_id BIGINT NOT NULL REFERENCES house_listings(id)
    )
    """

    create_user_house_listing_favorite_query = """
    CREATE TABLE IF NOT EXISTS user_house_listing_favorite(
        id BIGSERIAL PRIMARY KEY,
        created_at timestamptz DEFAULT CURRENT_TIMESTAMP NOT NULL,
        user_id BIGINT NOT NULL REFERENCES users(id),
        house_listing_id BIGINT NOT NULL REFERENCES house_listings(id)
    )
    """

    create_reviews_query = """
    CREATE TABLE IF NOT EXISTS reviews(
        id BIGSERIAL PRIMARY KEY,
        title VARCHAR(200) NOT NULL,
        review_comment text NOT NULL,
        rating DECIMAL(2, 1) NOT NULL,
        created_at timestamptz DEFAULT CURRENT_TIMESTAMP NOT NULL,
        user_id BIGINT NOT NULL REFERENCES users(id) 
    )
    """

    create_agencies_query = """
    CREATE TABLE IF NOT EXISTS agencies(
        id BIGSERIAL PRIMARY KEY,
        name VARCHAR(200) NOT NULL,
        website VARCHAR(1000) NOT NULL,
        nr_of_properties_sold BIGINT,
        final_price_median DECIMAL(15, 2),
        address_id BIGINT NOT NULL REFERENCES address(id) 
    )
    """

    create_realtor_users_query = """
    CREATE TABLE IF NOT EXISTS realtor_users(
        id BIGSERIAL PRIMARY KEY,
        first_name VARCHAR(200) NOT NULL,
        last_name VARCHAR(200) NOT NULL,
        description text NOT NULL,
        email VARCHAR(200) NOT NULL UNIQUE,
        phone_nr BIGINT NOT NULL,
        licence_number BIGINT NOT NULL UNIQUE,
        total_rating DECIMAL(2, 1),
        final_price_median DECIMAL(15, 2),
        created_at timestamptz DEFAULT CURRENT_TIMESTAMP NOT NULL,
        review_id BIGINT NOT NULL REFERENCES reviews(id),
        agnecy_id BIGINT NOT NULL REFERENCES agencies(id) 
    )
    """

    with con:
        with con.cursor() as cursor:
            cursor.execute(create_property_categorys_query)
            cursor.execute(create_cities_query)
            cursor.execute(create_municipality_query)
            cursor.execute(create_area_query)
            cursor.execute(create_address_query)
            cursor.execute(create_type_status)
            cursor.execute(create_house_listings_query)
            cursor.execute(create_images_query)
            cursor.execute(create_key_words_query)
            cursor.execute(create_key_words_listings_query)
            cursor.execute(create_user_type_query)
            cursor.execute(create_useres_query)
            cursor.execute(create_bids_query)
            cursor.execute(create_user_house_listing_favorite_query)
            cursor.execute(create_reviews_query)
            cursor.execute(create_agencies_query)
            cursor.execute(create_realtor_users_query)


if __name__ == "__main__":
    # Only reason to execute this file would be to create new tables, meaning it serves a migration file
    create_tables()
    print("Tables created successfully.")
