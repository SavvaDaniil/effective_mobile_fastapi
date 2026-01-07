

from fastapi import APIRouter, Request, Response, Depends, HTTPException, status, Security
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from internal.services.user_service import get_user_service, UserService
from internal.security.user_auth_service import get_user_auth_service, UserAuthService
from internal.view_models.base_response import BaseResponse
from internal.dto.user_dto import UserLoginDTO, UserRegistrationDTO, UserProfileEditDTO


bearer_scheme = HTTPBearer(auto_error=False)
routerUser = APIRouter()

@routerUser.api_route('', response_model=BaseResponse, methods=['DELETE'])
def delete_self_by_user(userService: UserService = Depends(get_user_service), userAuthService: UserAuthService = Depends(get_user_auth_service), credentials: HTTPAuthorizationCredentials = Security(bearer_scheme)):
    user_id: int = userAuthService.get_current_user_id_or_raise_http_exception(credentials=credentials)
    userService.delete_self_by_user(user_id=user_id)
    return BaseResponse()
    

@routerUser.api_route('/profile', response_model=BaseResponse, methods=['PUT'])
def profile_edit(userProfileEditDTO: UserProfileEditDTO, userService: UserService = Depends(get_user_service), userAuthService: UserAuthService = Depends(get_user_auth_service), credentials: HTTPAuthorizationCredentials = Security(bearer_scheme)):
    user_id: int = userAuthService.get_current_user_id_or_raise_http_exception(credentials=credentials)
    userService.edit_profile(user_id=user_id, userProfileEditDTO=userProfileEditDTO)
    return BaseResponse()

@routerUser.api_route('/profile', response_model=BaseResponse, methods=['GET'])
def profile_get(userService: UserService = Depends(get_user_service), userAuthService: UserAuthService = Depends(get_user_auth_service), credentials: HTTPAuthorizationCredentials = Security(bearer_scheme)):
    user_id: int = userAuthService.get_current_user_id_or_raise_http_exception(credentials=credentials)
    return BaseResponse(userProfileViewModel=userService.get_profile(user_id=user_id))


@routerUser.api_route('/registration', response_model=BaseResponse, methods=['POST'])
def registration(userRegistrationDTO: UserRegistrationDTO, userService: UserService = Depends(get_user_service)):
    access_token: str = userService.registration(userRegistrationDTO=userRegistrationDTO)
    return BaseResponse(access_token=access_token)


@routerUser.api_route('/login', response_model=BaseResponse, methods=['POST'])
def login(userLoginDTO: UserLoginDTO, userService: UserService = Depends(get_user_service)):
    access_token: str = userService.login(userLoginDTO=userLoginDTO)
    return BaseResponse(access_token=access_token)