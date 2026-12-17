from p2f_client.p2f_client import P2F_Client
from logger_tests import logger
from report_result import add_report 

def list_timeslices(client: P2F_Client):
    logger.debug("Trying to read timeslices from API")
    try:
        timeslice_list = client.harm_timeslice.list_timeslices()
        logger.debug(f'Successfully listed {len(timeslice_list)} timeslices from the API')
        add_report(test_name="LIST TIMESLICE", output_text=f"Timeslice list length {len(timeslice_list)}", status_code=100)
    except Exception as e:
        logger.debug(f"Timeslice listing failed with the message {e}")
        add_report(test_name="LIST TIMESLICE", output_text=e, status_code=999)