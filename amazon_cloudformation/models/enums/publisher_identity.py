from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PublisherIdentity(str, Enum):
    """The service used to verify the publisher identity. For more information, see Publishing extensions to make them
    available for public use in the CloudFormation Command Line Interface (CLI) User Guide."""

    AWS_MARKETPLACE = "AWS_Marketplace"
    GIT_HUB = "GitHub"
    BITBUCKET = "Bitbucket"

    __str__ = str.__str__


PublisherIdentityOrStr: TypeAlias = Annotated[PublisherIdentity | str, open_enum_validator(PublisherIdentity)]
