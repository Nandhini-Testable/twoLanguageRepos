"""Synthetic module with deliberately unused imports."""

import hashlib
import ssl
import xml.etree.ElementTree as unused_xml
import zlib

from performance_fixtures.high_complexity import route_shipment


def discounted_parcel(weight_kg: float) -> str:
    return route_shipment(weight_kg, False, False, False, False, False)