from random import randint, choice, random
from secrets import token_urlsafe
from p2f_client.p2f_client import P2F_Client
from logger_tests import logger
from report_result import add_report
from test_utils import create_random_lat, create_random_lon, create_random_float, ACCEPT_LIST
from test_admincheat import get_random_existing_uuid
import pandas as pd

def insert_location(client: P2F_Client):
    location_code = token_urlsafe(64)[:5]
    new_location = client.harm_location.data_model(
        location_name=f"{client.auth_email} Location {location_code}",
        location_code=location_code, 
        latitude=create_random_lat(),
        longitude=create_random_lon(),
        elevation=create_random_float(-1000, 5000),
        location_age=choice([0,0,0,0,0,0, randint(0, 5_000_000)])
    )
    logger.debug(f"Trying to insert the location {new_location.model_dump_json(exclude_unset=True)}")
    try: 
        new_location = client.harm_location.upload_harm_location(new_location=new_location)
        logger.debug("Inserted the new location")
        add_report(test_name="INSERT LOCATION", output_text=new_location.model_dump_json(exclude_unset=True), status_code=100)
    except Exception as e:
        logger.debug(f"Insert of location failed with message {e}")
        add_report(test_name="INSERT LOCATION", output_text=e, status_code=999)

def list_locations(client: P2F_Client):
    logger.debug("Trying to read locations from API")
    for accept_type in ACCEPT_LIST:
        try:
            location_list = client.harm_location.list_harm_locations(request_as=accept_type)
            if accept_type in ["json", "pandas"]: 
                logger.debug(f'Successfully listed {len(location_list)} locations from the API with accept type {accept_type}')
                success_text = f"Location list length {len(location_list)}"
            elif accept_type == "csv":
                location_list = pd.read_csv(location_list)
                logger.debug(f'Successfully listed locations from the API with accept type {accept_type}')
                success_text = "Location list retrieved successfully"
            elif accept_type == "parquet":
                location_list = pd.read_parquet(location_list)
                logger.debug(f'Successfully listed locations from the API with accept type {accept_type}')
                success_text = "Location list retrieved successfully"
            add_report(test_name=f"LIST LOCATION {accept_type}", output_text= success_text, status_code=100)
        except Exception as e:
            logger.debug(f"Location listing failed with the message {e}")
            add_report(test_name=f"LIST LOCATION {accept_type}", output_text=e, status_code=999)

def delete_location(client: P2F_Client):
    location_to_delete = get_random_existing_uuid("location")
    logger.debug(f"Trying to delete location {location_to_delete}")
    try:
        client.harm_location.delete_harm_location(location_id=location_to_delete)
        logger.debug("Successfully deleted the location")
        add_report(test_name="DELETE LOCATION", output_text="location deleted", status_code=100)
    except Exception as e:
        logger.debug(f"Failed to delete location with error {e}")
        add_report(test_name="DELETE LOCATION", output_text=e, status_code=999)