# Copyright (c) Meta Platforms, Inc. and affiliates.
# All rights reserved.
import pytest
from gcm.monitoring.coerce import non_negative_int


def test_non_negative_int_rejects_negative_value() -> None:
    with pytest.raises(ValueError, match="but got -1"):
        non_negative_int("-1")
