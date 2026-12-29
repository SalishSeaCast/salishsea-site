# Copyright 2014 – present by the Mesoscale Ocean and Atmospheric Dynamics (MOAD) group
# in the Department of Earth, Ocean, and Atmospheric Sciences
# at The University of British Columbia

# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at

#    https://www.apache.org/licenses/LICENSE-2.0

# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# SPDX-License-Identifier: Apache-2.0


"""Shared helpers for salishsea_site views."""

import arrow
from pyramid.httpexceptions import HTTPNotFound


def parse_results_date(request):
    """Parse ``results_date`` from ``request.matchdict`` in ``DDMMMYY`` format.

    Raises :py:exc:`pyramid.httpexceptions.HTTPNotFound` if the date string is
    malformed or represents an invalid calendar date.
    """
    try:
        return arrow.get(request.matchdict["results_date"], "DDMMMYY")
    except ValueError as exc:
        raise HTTPNotFound("Invalid results date") from exc
