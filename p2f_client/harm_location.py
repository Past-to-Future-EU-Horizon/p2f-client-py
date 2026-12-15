# Local libraries
from p2f_pydantic.harm_location import HARM_Bounding_Box, HARM_Location
from .conn import eval_non_ok_return
from .conn import ACCEPT_LIST, ACCEPT_DICT
from .conn import standard_ACCEPT_returns
# Third Party Libraries
# Batteries included libraries
from uuid import UUID
from typing import Optional, List, Union, Literal

class harm_location:
    """Class for interacting with locations on the P2F API. 
    """   
    def __init__(self, p2fclient):
        self.p2fclient = p2fclient
        self.base_url = p2fclient.base_url
        self.prefix = "harm-data-locations/"
        self.hdl_url = self.base_url / self.prefix
        self.data_model = HARM_Location
        self.bounding_box = HARM_Bounding_Box
    def upload_harm_location(self, new_location: HARM_Location) -> HARM_Location:
        """Upload a location to the P2F API

        :param new_location: Location to be uploaded to the API
        :type new_location: p2f_pydantic.harm_data_metadata.HARM_Location
        :return: The new location as processed by the API 
        :rtype: p2f_pydantic.harm_data_metadata.HARM_Location
        """
        with self.p2fclient.sessionmaker() as session:
            if self.p2fclient.health_check(session=session):
                r = session.post(self.hdl_url, 
                                data=new_location.model_dump_json(exclude_unset=True))
                if r.ok:
                    return HARM_Location(**r.json())
                else: 
                    eval_non_ok_return(r.status_code)
    def list_harm_locations(self,
                            bounding_box: Optional[HARM_Bounding_Box]=None,
                            location_name: Optional[str]=None, 
                            location_code: Optional[str]=None, 
                            minimum_elevation: Optional[float]=None,
                            maximum_elevation: Optional[float]=None,
                            min_location_age: Optional[float]=None,
                            max_location_age: Optional[float]=None, 
                            dataset_id: Optional[UUID]=None,
                            datatype_id: Optional[UUID]=None, 
                            record_hash: Optional[str]=None, 
                            active_locations: Optional[bool] = None,
                            request_as: Optional[Literal[ACCEPT_LIST]] = "pandas") -> List[HARM_Location]:
        """A list of locations based on the filters provided. 

        :param bounding_box: Bounding box with N, E, S, W defined in WGS84 Decimal Degrees, defaults to None
        :type bounding_box: Optional[p2f_pydantic.harm_data_metadata.HARM_Bounding_Box], optional
        :param location_name: Name of the location, defaults to None
        :type location_name: Optional[str], optional
        :param location_code: Location code, defaults to None
        :type location_code: Optional[str], optional
        :param minimum_elevation: A minimum elevation in meters above sea level (negative for under sea level/depth), defaults to None
        :type minimum_elevation: Optional[float], optional
        :param maximum_elevation: A maximum elevation in meters above sea level (negative for under sea level/depth), defaults to None
        :type maximum_elevation: Optional[float], optional
        :param dataset_id: Associated dataset ID of the location, defaults to None
        :type dataset_id: Optional[UUID], optional
        :return: List of HARM Locations 
        :rtype: p2f_pydantic.harm_data_metadata.HARM_Location
        """
        if dataset_id is not None:
            dataset_id = str(dataset_id)
        if datatype_id is not None:
            datatype_id = str(datatype_id)
        params = {
            "bounding_box": bounding_box,
            "location_name": location_name,
            "location_code": location_code, 
            "minimum_elevation": minimum_elevation,
            "maximum_elevation": maximum_elevation,
            "min_location_age": min_location_age,
            "max_location_age": max_location_age,
            "dataset_id": dataset_id,
            "datatype_id": datatype_id,
            "record_hash": record_hash,
            "active_locations": active_locations,
            }
        params = {x: y for x, y in params.items() if y != None}
        with self.p2fclient.sessionmaker() as session:
            if self.p2fclient.health_check(session=session):
                session.headers.update({"Accept": ACCEPT_DICT[request_as]})
                r = session.get(self.hdl_url,
                                params=params)
                # return [HARM_Location(**x) for x in r.json()]
                return standard_ACCEPT_returns(r=r, request_as=request_as, pydantic_object=HARM_Location)
    def get_harm_location(self, location_id: UUID) -> HARM_Location:
        """Retrieve an individual HARM Location by its location identifier

        :param location_id: Location identifier from the API
        :type location_id: UUID
        :return: HARM Location from the API
        :rtype: p2f_pydantic.harm_data_metadata.HARM_Location
        """
        with self.p2fclient.sessionmaker() as session:
            if self.p2fclient.health_check(session=session):
                r = session.get(self.hdl_url/str(location_id))
                if r.ok:
                    return HARM_Location(**r.json())
                else: 
                    eval_non_ok_return(r.status_code)
    def delete_harm_location(self, location_id: UUID):
        """Delete a location from the API

        :param location_id: location identifier from the API
        :type location_id: UUID
        """
        with self.p2fclient.sessionmaker() as session:
            if self.p2fclient.health_check(session=session):
                r = session.delete(self.hdl_url/str(location_id))
    def assign_location_to_record(self, location_id: UUID, record_hash: str):
        """Assign a location to a record hash

        :param location_id: location identifier from the API
        :type location_id: UUID
        :param record_hash: Record hash
        :type record_hash: str
        """
        # params = {"location_id": str(location_id),
        #           "record_hash": record_hash}
        assign_url = self.hdl_url / "assign-record"
        assign_url.args["location_id"] = str(location_id)
        assign_url.args["record_hash"] = record_hash
        with self.p2fclient.sessionmaker() as session:
            if self.p2fclient.health_check(session=session):
                r = session.post(assign_url)
    def remove_location_from_record(self, location_id: UUID, record_hash: str):
        """Remove a location assigned to a record hash

        :param location_id: location identifier from the API
        :type location_id: UUID
        :param record_hash: Record hash
        :type record_hash: str
        """
        # params = {"location_id": str(location_id),
        #           "record_hash": record_hash}
        remove_url = self.hdl_url / "remove-record"
        remove_url.args["location_id"] = str(location_id)
        remove_url.args["record_hash"] = record_hash
        with self.p2fclient.sessionmaker() as session:
            if self.p2fclient.health_check(session=session):
                r = session.post(remove_url)
    def assign_location_to_dataset(self, location_id: UUID, dataset_id: UUID):
        """Assign a location to a dataset

        :param location_id: Unique ID of location from server
        :type location_id: UUID
        :param dataset_id: Unique ID of dataset from server
        :type dataset_id: UUID
        """
        assign_url = self.hdl_url / "assign-dataset"
        assign_url.args["location_id"] = str(location_id)
        assign_url.args["record_hash"] = str(dataset_id)
        with self.p2fclient.sessionmaker() as session:
            if self.p2fclient.health_check(session=session):
                r = session.post(assign_url)
    def remove_location_from_dataset(self, location_id: UUID, dataset_id: UUID):
        """Remove a location assigned to a dataset

        :param location_id: Unique ID of location from server
        :type location_id: UUID
        :param dataset_id: Unique ID of dataset from server
        :type dataset_id: UUID
        """
        remove_url = self.hdl_url / "remove-dataset"
        remove_url.args["location_id"] = str(location_id)
        remove_url.args["record_hash"] = str(dataset_id)
        with self.p2fclient.sessionmaker() as session:
            if self.p2fclient.health_check(session=session):
                r = session.post(remove_url)