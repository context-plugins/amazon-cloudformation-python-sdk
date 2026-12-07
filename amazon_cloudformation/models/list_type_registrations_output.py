from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTypeRegistrationsOutput(SdkBaseModel):
    registration_token_list: Optional[list[str]] = Field(default=UNSET, alias="RegistrationTokenList")
    """A list of extension registration tokens. Use DescribeTypeRegistration to return detailed information about a type
    registration request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the request doesn't return all the remaining results, NextToken is set to a token. To retrieve the next set of
    results, call this action again and assign that token to the request object's NextToken parameter. If the request
    returns all results, NextToken is set to null."""


class ListTypeRegistrationsOutputDict(TypedDict):
    registration_token_list: NotRequired[list[str]]
    next_token: NotRequired[str]
