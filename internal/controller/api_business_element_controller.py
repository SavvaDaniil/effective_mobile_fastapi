from fastapi import APIRouter, Request, Response, Depends, HTTPException, status, Security
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from internal.view_models.base_response import BaseResponse
from internal.security.user_auth_service import get_user_auth_service, UserAuthService
from internal.services.business_element_service import get_business_element_service, BusinessElementService

bearer_scheme = HTTPBearer(auto_error=False)
routerBusinessElement = APIRouter()

@routerBusinessElement.api_route("/{business_element_name}", response_model=BaseResponse, methods=['GET'])
def get_business_element(
    business_element_name: str, 
    userAuthService: UserAuthService = Depends(get_user_auth_service), 
    businessElementService: BusinessElementService = Depends(get_business_element_service), 
    credentials: HTTPAuthorizationCredentials = Security(bearer_scheme)
    ):
    user_id: int = userAuthService.get_current_user_id_or_raise_http_exception(credentials=credentials)
    businessElementService.get_by_name(user_id=user_id, businessElement_name=business_element_name)
    return BaseResponse()

@routerBusinessElement.api_route("/{business_element_name}", response_model=BaseResponse, methods=['POST'])
def update_business_element(
    business_element_name: str, 
    userAuthService: UserAuthService = Depends(get_user_auth_service), 
    businessElementService: BusinessElementService = Depends(get_business_element_service), 
    credentials: HTTPAuthorizationCredentials = Security(bearer_scheme)
    ):
    user_id: int = userAuthService.get_current_user_id_or_raise_http_exception(credentials=credentials)
    businessElementService.update_by_name_and_any_value(user_id=user_id, businessElement_name=business_element_name, any_value=None)
    return BaseResponse()

@routerBusinessElement.api_route("/{business_element_name}", response_model=BaseResponse, methods=['DELETE'])
def delete_business_element(
    business_element_name: str, 
    userAuthService: UserAuthService = Depends(get_user_auth_service), 
    businessElementService: BusinessElementService = Depends(get_business_element_service), 
    credentials: HTTPAuthorizationCredentials = Security(bearer_scheme)
    ):
    user_id: int = userAuthService.get_current_user_id_or_raise_http_exception(credentials=credentials)
    businessElementService.delete_by_name_and_any_value(user_id=user_id, businessElement_name=business_element_name, any_value=None)
    return BaseResponse()