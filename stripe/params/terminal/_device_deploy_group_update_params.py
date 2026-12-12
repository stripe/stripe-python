# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from typing import List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class DeviceDeployGroupUpdateParams(TypedDict):
    compatible_device_types: NotRequired[
        List[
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
    ]
    """
    List of compatible device types for this device deploy group.
    """
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """
    name: NotRequired[str]
    """
    Name of the device deploy group.
    """
