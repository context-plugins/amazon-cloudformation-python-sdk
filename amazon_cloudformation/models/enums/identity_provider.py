from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdentityProvider(str, Enum):
    """The type of account used as the identity provider when registering this publisher with CloudFormation."""

    AWS_MARKETPLACE = "AWS_Marketplace"
    GIT_HUB = "GitHub"
    BITBUCKET = "Bitbucket"

    __str__ = str.__str__


IdentityProviderOrStr: TypeAlias = Annotated[IdentityProvider | str, open_enum_validator(IdentityProvider)]
