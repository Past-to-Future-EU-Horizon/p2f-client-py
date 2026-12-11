# CHANGELOG

### v0.0.52 - 2026-12-11

* Enable table download of harm age
* Fix json return error in keywords

### v0.0.51 - 2026-11-23

* Automatic retry on certain 5** API server errors

### v0.0.50 - 2026-11-09

* Update the way requests are made to use a session with automatic retries. 
* Move the health-check into the parent client object. 
* Move base headers setting to parent client object. 
* Add integration tests
* Add docker dependency to dev pyproject.toml
* Season and Seasonality creation now return the server created objects. 

### v0.0.48 - 2026-10-30

* Add dataset_id filter to harm_age
* Add dataset_id, datatype_id, record_hash, and location_id filters to harm_reference
* Add dataset_id, datatype_id, record_hash, core_id, and core_segment_id filters to harm_data_record

### v0.0.47 - 2026-10-30

* Add more filters to harm_numerical

### v0.0.46 - 2026-10-29

* Add location_id filter to datatypes

### v0.0.44 - 2026-10-29

* add new filter parameters to dataset list

### v0.0.43 - 2026-10-29

* Fix issue with UUID to String conversion

### v0.0.42 - 2026-10-28

* Add more options to harm data types for better filtering
* Add more options to harm location for better filtering
* Add more options to harm core and core segment for better filtering

### v0.0.41 - 2026-10-26 

* Fix bug with accept list and dict

### v0.0.40 - 2026-10-22

* Add new request filetypes to Numeric
* Add numeric statistics endpoint
* Update list numerics methods

### v0.0.39 - 2026-10-12

* Fix harm_location where location_identifier was not changed to location_id
* New p2f-pydantic version

### v0.0.38 - 2026-10-12

* Add harm_timeslice assign and remove for dataset
* Update harm_timeslice assign and remove for record
* Add new boolean active data flag for harm_location

### v0.0.37 - 2026-10-07

* Fix a bug with UUID() object encoding and making REST API requests

### v0.0.36 - 2026-10-07

* Add HARM Core and HARM Core Segment to client library

### v0.0.35 - 2026-09-15 

* Update HARM locations with assignment in line with p2f-api v0.0.122

### v0.0.34 - 2026-09-07

* Bump p2f-pydantic version to v0.0.34 due to annotation error in v0.0.33
* Due to error in API library, skipping p2f-client-py v0.0.31-0.0.33

### v0.0.30 - 2026-08-28

* Add assign and remove to endpoints that have an assign and remove
* Complete methods in harm_age for record list, get, and delete

### v0.0.28 - 2026-08-27

* Add `is_proxy` boolean search flag to harm_data_types list function. 

### v0.0.27 - 2026-07-15

* Update return of request token function of the base API client - improvement more for the p2f-portal. 

### v0.0.26 - 2026-06-19

* Due to usage of the client library change, the .p2f config file and setup is removed. As most interaction and use of the p2f-client-py library will be through the Streamlit based Portal, variable based usage will be better. In the future the authentication method will be moved to OpenID Connect (OIDC) and this method will go away. 

### v0.0.25 - 2026-06-19

* Add Season
* Add seasonality

### v0.0.24 - 2026-06-19

* Together with v0.0.23 as CHANGELOG was missed
* Add keywords with v0.0.80 of the API library

### v0.0.22 - 2026-06-08

* More bug fixes from previous authorization method

### v0.0.21 - 2026-06-08

* Upgrade minimum p2f-pydantic version
* Bug fixes from p2f-pydantic upgrade

### v0.0.20 - 2026-05-04

* Fix issue with .p2f/CONFIG file and TOKEN vs TOKEN_EXPIRATION parameter recognition
* Re-align with API and new security model with API Key and Email in headers

### v0.0.18 - 2026-04-21

* Elaborate more the README.md
* Add .data_model to client libraries for easy p2f-pydantic model access

### v0.0.17 - 2026-04-21

* Add link_git functionality to link a git repository to a dataset
* Change authorization json serializer name
* Add and fix assign and remove urls and methods within several functions

### v0.0.16 - 2026-04-21

* Added docstrings to client library
* Removed the queue and upload queue functions
* Removed the queue and upload queue example from the client_library_testing.ipynb
* Filled out more return types in many objects