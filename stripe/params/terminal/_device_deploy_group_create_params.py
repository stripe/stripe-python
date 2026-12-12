# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._request_options import RequestOptions
from typing import List, Union
from typing_extensions import Literal, NotRequired


class DeviceDeployGroupCreateParams(RequestOptions):
    compatible_device_types: List[
        Union[
            Literal[
                "stripe_s700",
                "stripe_s700_devkit",
                "stripe_s710",
                "stripe_s710_devkit",
                "stripe_t600",
                "stripe_t600_devkit",
                "verifone_ux700",
                "verifone_ux700_devkit",
                "verifone_v660p",
                "verifone_v660p_devkit",
            ],
            str,
        ]
    ]
    """
    List of compatible device types for this device deploy group.
    """
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """
    is_default: NotRequired[bool]
    """
    Whether or not this is the default device deploy group.
    """
    name: str
    """
    Name of the device deploy group.
    """
