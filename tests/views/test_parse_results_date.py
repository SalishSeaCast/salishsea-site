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


"""Unit tests for shared view helpers in salishsea_site.views."""

import arrow
import pytest
from pyramid.httpexceptions import HTTPNotFound
from pyramid.threadlocal import get_current_request

from salishsea_site.views import parse_results_date


@pytest.mark.usefixtures("pconfig")
class TestParseResultsDate:
    """Unit tests for parse_results_date helper."""

    @pytest.mark.parametrize(
        "date_str, expected",
        [
            ("19jul16", arrow.get("2016-07-19")),
            ("19JUL16", arrow.get("2016-07-19")),
            ("29feb24", arrow.get("2024-02-29")),
        ],
    )
    def test_valid_results_date(self, date_str, expected):
        request = get_current_request()
        request.matchdict = {"results_date": date_str}
        assert parse_results_date(request) == expected

    @pytest.mark.parametrize(
        "date_str",
        [
            "19juj16",
            "31apr26",
            "29feb25",
            "00jan26",
            "19jul16extra",
            "19jul2016",
            "",
        ],
    )
    def test_invalid_results_date_raises_httpnotfound(self, date_str):
        request = get_current_request()
        request.matchdict = {"results_date": date_str}
        with pytest.raises(HTTPNotFound) as exc_info:
            parse_results_date(request)
        assert exc_info.value.detail == "Invalid results date"
