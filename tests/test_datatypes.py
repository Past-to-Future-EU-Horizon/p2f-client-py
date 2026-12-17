from random import randint, choice
from secrets import token_urlsafe
from urllib import response
from p2f_client.harm_data_types import harm_data_type
from p2f_client.p2f_client import P2F_Client
from logger_tests import logger
from report_result import add_report
from test_utils import ACCEPT_LIST
from test_admincheat import get_random_existing_uuid
import pandas as pd

def insert_datatype(client: P2F_Client):
    logger.debug("Running insert datatype")
    new_datatype = client.harm_data_type.data_model(
        measure=choice(["CO2 Concentration", "Voltage", "Power", "Fecundity", "Distance", "Force"]),
        unit_of_measurement=choice(["Index", "Mols", "Volts", "Watts", "Newtons", "Meters", "Centimeters", "Kilometers"]),
        method=choice(["Direct measurement", "Wind Vane", "Taste Test", "Potentiometer", "Cyanamometer", "Wireless"]),
        calibration=choice(["None", "Finger in the wind", "Erasmus et. al., 1534", "We asked the dataset how it felt", "Emmentaller 2020"]),
        is_proxy=choice([True, False])
    )
    logger.debug("Created datatype, trying to insert")
    try: 
        new_datatype = client.harm_data_type.upload_data_type(new_data_type=new_datatype)
        add_report(test_name="INSERT DATA TYPE", output_text=new_datatype.model_dump_json(exclude_unset=True), status_code=100)
        logger.debug(f"New data type: {new_datatype.model_dump_json(exclude_unset=True)}")
    except Exception as e:
        add_report(test_name="INSERT DATA TYPE", output_text=e, status_code=999)

def list_datatypes(client: P2F_Client):
    logger.debug("Running list datatypes")
    for accept_type in ACCEPT_LIST:
        try:
            datatypes_list = client.harm_data_type.list_data_types(request_as=accept_type)
            if accept_type in ["json", "pandas"]: 
                logger.debug(f'Successfully listed {len(datatypes_list)} data types from the API with accept type {accept_type}')
                success_text = f"Data types list length {len(datatypes_list)}"
            elif accept_type == "csv":
                datatypes_list = pd.read_csv(datatypes_list)
                logger.debug(f'Successfully listed data types from the API with accept type {accept_type}')
                success_text = "Data types list retrieved successfully"
            elif accept_type == "parquet":
                datatypes_list = pd.read_parquet(datatypes_list)
                logger.debug(f'Successfully listed data types from the API with accept type {accept_type}')
                print("Listed parquet datatypes:",datatypes_list)
                success_text = "Data types list retrieved successfully"
            add_report(test_name=f"LIST DATATYPES {accept_type}", output_text= success_text, status_code=100)
        except Exception as e:
            logger.debug(f"Data types listing failed with the message {e}")
            logger.debug(response.content(harm_data_type))
            add_report(test_name=f"LIST DATATYPES {accept_type}", output_text=e, status_code=999)
    try:
        datatype_list = client.harm_data_type.list_data_types()
        logger.debug("Listed data types")
        add_report(test_name="LIST DATA TYPES", output_text=f"Number of data types: {len(datatype_list)}", status_code=100)
    except Exception as e:
        logger.debug(f"Error with listing data types: {e}")
        add_report(test_name="LIST DATA TYPES", output_text=e, status_code=999)

def delete_datatype(client: P2F_Client):
    datatype_to_delete = get_random_existing_uuid("datatype")
    try: 
        client.harm_data_type.delete_data_type(datatype_to_delete)
        add_report(test_name="DELETE DATA TYPE", output_text="datatype deleted", status_code=100)
    except Exception as e:
        add_report(test_name="DELETE DATA TYPE", output_text=e, status_code=999)