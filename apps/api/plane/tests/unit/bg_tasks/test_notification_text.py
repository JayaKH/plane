# Copyright (c) 2023-present Plane Software, Inc. and contributors
# SPDX-License-Identifier: AGPL-3.0-only
# See the LICENSE file for details.

import pytest

from plane.bgtasks.notification_text import comment_to_plain_text, mention_in_comment_message


@pytest.mark.unit
def test_comment_to_plain_text_keeps_mentions_and_multiline_content():
    html = (
        '<p>Please check <mention-component entity_name="user_mention">@alice</mention-component></p>'
        "<p>Second line, with a comma.</p>"
    )

    assert comment_to_plain_text(html) == ("Please check @alice\nSecond line, with a comma.")


@pytest.mark.unit
def test_comment_to_plain_text_ignores_scripts_and_empty_markup():
    assert comment_to_plain_text("<script>alert(1)</script><p>Visible</p>") == "Visible"
    assert comment_to_plain_text("<p><br></p>") == ""
    assert comment_to_plain_text(None) == ""


@pytest.mark.unit
def test_mention_in_comment_message_appends_detail_only_when_present():
    assert mention_in_comment_message("Bob", "API bug", "Please inspect line 42") == (
        "Bob has mentioned you in a comment in issue API bug\nPlease inspect line 42"
    )
    assert mention_in_comment_message("Bob", "API bug", "") == ("Bob has mentioned you in a comment in issue API bug")
