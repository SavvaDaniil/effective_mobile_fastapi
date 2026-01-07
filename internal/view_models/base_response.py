
from pydantic import BaseModel
from typing import Optional

from internal.view_models.user_view_models import UserProfileViewModel

class BaseResponse(BaseModel):
    
    error: Optional[str] = None
    access_token: Optional[str] = None

    userProfileViewModel: Optional[UserProfileViewModel] = None