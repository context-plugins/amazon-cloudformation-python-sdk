from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_variant_mvapjp import TypeVariantMvapjpOrStr


class DeactivateTypeInput(SdkBaseModel):
    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The type name of the extension in this account and Region. If you specified a type name alias when enabling the
    extension, use the type name alias. Conditional: You must specify either Arn, or TypeName and Type."""

    type_: Optional[TypeVariantMvapjpOrStr] = Field(default=UNSET, alias="Type")
    """The extension type. Conditional: You must specify either Arn, or TypeName and Type."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) for the extension in this account and Region. Conditional: You must specify either
    Arn, or TypeName and Type."""


class DeactivateTypeInputDict(TypedDict):
    type_name: NotRequired[str]
    type_: NotRequired[TypeVariantMvapjpOrStr]
    arn: NotRequired[str]
