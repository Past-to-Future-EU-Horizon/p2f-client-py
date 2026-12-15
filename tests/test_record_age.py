from random import randint, choice
from p2f_client.p2f_client import P2F_Client
from test_admincheat import get_random_existing_uuid
from test_utils import ACCEPT_LIST
from report_result import add_report
from logger_tests import logger
import pandas as pd

def create_ages(client: P2F_Client):
    rec_count = 0
    while rec_count < 1:
        dataset_id = get_random_existing_uuid("dataset")
        record_hashes = client.harm_data_records.list_remote_records(dataset_id=dataset_id)
        rec_count = len(record_hashes)
    logger.debug(f"AGES: Number of record_hashes: {rec_count}")
    for rec in record_hashes:
        logger.debug("AGES: Starting new age")
        age_mean = randint(100, 20_000_000)
        with_confidence = choice([False, False, False, True])
        if with_confidence:
            logger.debug("AGES: confidence was True")
            younger = age_mean - (age_mean * 0.35)
            older = age_mean + (age_mean * 0.35)
            younger, older = int(younger), int(older)
            age_younger = randint(younger, age_mean-1)
            age_older = randint(age_mean+1, older)
        else:
            logger.debug("AGES: confidence was False")
            age_younger, age_older = None, None
        new_age = client.harm_age.data_model(fk_record_hash=rec.record_hash,
                                             age_mean=age_mean,
                                             age_recent=age_younger,
                                             age_oldest=age_older,
                                             reference_zero=choice([1950, 2000]))
        try:
            logger.debug(f"AGES: Trying to upload {new_age}")
            new_age = client.harm_age.upload_harm_age(new_age)
            add_report(test_name="CREATE HARM AGE", output_text=new_age.model_dump_json(exclude_unset=True), status_code=100)
        except Exception as e:
            add_report(test_name="CREATE HARM AGE", output_text=e, status_code=999)

def list_ages(client: P2F_Client): 
    for accept_type in ACCEPT_LIST:
        try:
            ages = client.harm_age.list_harm_ages(request_as=accept_type)
            if accept_type in ["json", "pandas"]:
                logger.debug(f"AGES: Retrieved ages: {len(ages)} ages from api for accept_type {accept_type}")
                success_text = f"Retrieved {len(ages)} ages successfully"
            elif accept_type == "csv":
                ages = pd.read_csv(ages)
                logger.debug(f"Retrieved ages from api for accept_type {accept_type}")
                success_text = f"Retrieved ages successfully"
            elif accept_type == "parquet":
                ages = pd.read_parquet(ages)
                logger.debug(f"Retrieved ages from api for accept_type {accept_type}")
                success_text = f"Retrieved ages successfully"
            add_report(test_name=f"READ HARM AGE {accept_type}", output_text=success_text, status_code=100)
        except Exception as e:
            logger.debug(f"Ages listing failed with the message {e}")
            add_report(test_name=f"READ HARM AGE {accept_type}", output_text=e, status_code=999)