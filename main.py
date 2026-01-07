
import uvicorn
from fastapi import FastAPI, Request, Response, status, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from internal.custom_exceptions.not_critical_custom_exception import NotCriticalCustomException
from internal.custom_exceptions.user_custom_exceptions import UserHaveNoAccessToBusinessElementPermissionException
from internal.controller.api_user_controller import routerUser
from internal.view_models.base_response import BaseResponse
from internal.controller.api_business_element_controller import routerBusinessElement
from check_on_startup_for_demo import check_on_startup

app: FastAPI = FastAPI(debug=True)
app.add_middleware(
   CORSMiddleware,
   allow_origins=["*"],
   allow_credentials=True,
   allow_methods=["*"],
   allow_headers=["*"],
)
app.include_router(routerUser, prefix="/api/user")
app.include_router(routerBusinessElement, prefix="/api/business_element")

@app.on_event("startup")
def check_on_startup_for_demo():
    check_on_startup()

@app.exception_handler(UserHaveNoAccessToBusinessElementPermissionException)
def user_have_no_access_to_business_element_permission_exception_handler(request: Request, e: UserHaveNoAccessToBusinessElementPermissionException):
    return Response(content=BaseResponse(error=str(e)).json(), status_code=403, media_type="application/json")

@app.exception_handler(HTTPException)
def http_exception_handler(request: Request, e: HTTPException):
    return Response(content=BaseResponse(error=str(e)).json(), status_code=e.status_code, media_type="application/json")

@app.exception_handler(NotCriticalCustomException)
def not_critical_handler(request: Request, e: NotCriticalCustomException):
    return Response(content=BaseResponse(error=str(e)).json(), status_code=400, media_type="application/json")

@app.exception_handler(Exception)
def unknown_exception_handler(request: Request, e: Exception):
    return Response(content=BaseResponse(error="unknown").json(), status_code=500, media_type="application/json")


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8081)