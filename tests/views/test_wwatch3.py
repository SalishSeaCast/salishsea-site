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


"""Unit tests for wwatch3 views module.

.. note:: :py:func:`pconfig` fixture is defined in :file:`tests/conftest.py`.
"""

import arrow
import pytest
from pyramid.httpexceptions import HTTPNotFound
from pyramid.threadlocal import get_current_request

from salishsea_site.views import wwatch3


@pytest.mark.usefixtures("pconfig")
@pytest.mark.parametrize(
    "view_func, run_type, run_type_title",
    [
        (wwatch3.forecast_publish, "forecast", "Forecast"),
        (wwatch3.forecast2_publish, "forecast2", "Preliminary Forecast"),
    ],
)
class TestPublishViews:
    """Unit tests for wwatch3 forecast_publish and forecast2_publish views."""

    def test_valid_date_with_figures(
        self, monkeypatch, view_func, run_type, run_type_title
    ):
        def mock_available(self, run_type, run_date, model="nemo"):
            return [True, False]

        monkeypatch.setattr(wwatch3.FigureGroup, "available", mock_available)
        request = get_current_request()
        request.matchdict = {"results_date": "19jul16"}
        data = view_func(request)
        assert data == {
            "results_date": arrow.get("2016-07-19"),
            "run_type_title": run_type_title,
            "run_type": run_type,
            "run_date": arrow.get("2016-07-19"),
            "figures": wwatch3.wave_height_period_figure_group,
            "figures_available": [True, False],
        }

    def test_no_figures_raises_httpnotfound(
        self, monkeypatch, view_func, run_type, run_type_title
    ):
        def mock_available(self, run_type, run_date, model="nemo"):
            return [False, False]

        monkeypatch.setattr(wwatch3.FigureGroup, "available", mock_available)
        request = get_current_request()
        request.matchdict = {"results_date": "19jul16"}
        with pytest.raises(HTTPNotFound):
            view_func(request)

    @pytest.mark.parametrize("date_str", ["19juj16", "31apr26", "29feb25"])
    def test_invalid_results_date_raises_httpnotfound(
        self, view_func, run_type, run_type_title, date_str
    ):
        request = get_current_request()
        request.matchdict = {"results_date": date_str}
        with pytest.raises(HTTPNotFound) as exc_info:
            view_func(request)
        assert exc_info.value.detail == "Invalid results date"
