# -*- coding: utf-8 -*-
# File generated from our OpenAPI spec
from stripe._request_options import RequestOptions
from typing import List, Union
from typing_extensions import Literal, NotRequired, TypedDict


class ReaderListParams(RequestOptions):
    deployment_details: NotRequired["ReaderListParamsDeploymentDetails"]
    """
    Filters readers by deployment details
    """
    device_deploy_group: NotRequired[str]
    """
    Filters readers by device deploy group
    """
    device_health: NotRequired[
        "Literal['needs_attention', 'no_issues_detected', 'unavailable']|str"
    ]
    """
    Filters readers by device health
    """
    device_health_details: NotRequired["ReaderListParamsDeviceHealthDetails"]
    """
    Filters readers by a device health condition type
    """
    device_type: NotRequired[
        "Literal['bbpos_chipper2x', 'bbpos_wisepad3', 'bbpos_wisepos_e', 'mobile_phone_reader', 'simulated_stripe_s700', 'simulated_stripe_s710', 'simulated_stripe_t600', 'simulated_verifone_m425', 'simulated_verifone_p630', 'simulated_verifone_ux700', 'simulated_verifone_v660p', 'simulated_wisepos_e', 'stripe_m2', 'stripe_s700', 'stripe_s700_devkit', 'stripe_s710', 'stripe_s710_devkit', 'stripe_t600', 'stripe_t600_devkit', 'verifone_P400', 'verifone_m425', 'verifone_p630', 'verifone_ux700', 'verifone_ux700_devkit', 'verifone_v660p', 'verifone_v660p_devkit']|str"
    ]
    """
    Filters readers by device type
    """
    ending_before: NotRequired[str]
    """
    A cursor for use in pagination. `ending_before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with `obj_bar`, your subsequent call can include `ending_before=obj_bar` in order to fetch the previous page of the list.
    """
    expand: NotRequired[List[str]]
    """
    Specifies which fields in the response should be expanded.
    """
    limit: NotRequired[int]
    """
    A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 10.
    """
    location: NotRequired[str]
    """
    A location ID to filter the response list to only readers at the specific location
    """
    serial_number: NotRequired[str]
    """
    Filters readers by serial number
    """
    starting_after: NotRequired[str]
    """
    A cursor for use in pagination. `starting_after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with `obj_foo`, your subsequent call can include `starting_after=obj_foo` in order to fetch the next page of the list.
    """
    status: NotRequired["Literal['offline', 'online']|str"]
    """
    A status filter to filter readers to only offline or online readers
    """


class ReaderListParamsDeploymentDetails(TypedDict):
    completion_statuses: List[
        Union[
            Literal[
                "deferred_battery_insufficient",
                "deferred_user",
                "failed_download",
                "failed_install",
                "failed_unknown",
                "pending",
                "served",
                "success",
            ],
            str,
        ]
    ]
    """
    Filters readers by deployment completion status
    """


class ReaderListParamsDeviceHealthDetails(TypedDict):
    type: NotRequired["Literal['unrecoverable_tamper']|str"]
    """
    Filters readers by a device health condition type.
    """
