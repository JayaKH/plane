# Copyright (c) 2023-present Plane Software, Inc. and contributors
# SPDX-License-Identifier: AGPL-3.0-only
# See the LICENSE file for details.

"""Plain-text formatting for mention notifications."""

from html.parser import HTMLParser


class _CommentTextExtractor(HTMLParser):
    _block_tags = {"p", "br", "div", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6"}
    _skip_tags = {"script", "style"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.skip_depth = 0

    def handle_starttag(self, tag, attrs):
        if tag in self._skip_tags:
            self.skip_depth += 1
        elif tag in self._block_tags and not self.skip_depth:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in self._skip_tags and self.skip_depth:
            self.skip_depth -= 1
        elif tag in self._block_tags and not self.skip_depth:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.skip_depth:
            self.parts.append(data)


def comment_to_plain_text(value):
    """Convert comment HTML to readable text without changing mention content."""
    if not value:
        return ""
    parser = _CommentTextExtractor()
    parser.feed(value if isinstance(value, str) else str(value))
    parser.close()
    text = "".join(parser.parts).replace("\xa0", " ")
    lines = [" ".join(line.split()) for line in text.splitlines()]
    return "\n".join(line for line in lines if line).strip()


def mention_in_comment_message(actor_name, issue_name, comment_text):
    """Keep the existing first line and put the comment detail on a new line."""
    message = f"{actor_name} has mentioned you in a comment in issue {issue_name}"
    detail = (comment_text or "").strip()
    return f"{message}\n{detail}" if detail else message
