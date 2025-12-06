"""pymd_noescape_plugin for MarkdownIt

Use case: prevent escaping some characters specific to Python Markdown
extensions when using this plugin in mdformat.

SmartyPants and SmartSymbols extensions:

- https://python-markdown.github.io/extensions/smarty/
- https://facelessuser.github.io/pymdown-extensions/extensions/smartsymbols/

Critic extension:

- https://facelessuser.github.io/pymdown-extensions/extensions/critic/

This is very basic attempt and does not do any matching of opening and closing
tokens.
"""

import re

from markdown_it import MarkdownIt
from markdown_it.rules_inline import StateInline

PATTERN_PYMD_SMART = re.compile(
    r"("
    + r"(?P<smart_harr>\<--\>)|(?P<smart_larr>\<--)|(?P<smart_rarr>--\>)"
    + r"|(?P<smart_laquo>\<\<)|(?P<smart_raquo>\>\>)"
    + r")"
)

PATTERN_PYMD_CRITIC = re.compile(
    r"("
    + r"(?P<insert_begin>{\+\+)|(?P<insert_end>\+\+})"
    + r"|(?P<remove_begin>{--)|(?P<remove_end>--})"
    + r"|(?P<subst_begin>{~~)|(?P<subst_middle>~\>)|(?P<subst_end>~~})"
    + r"|(?P<highlight_begin>{==)|(?P<highlight_end>==})"
    + r"|(?P<comment_begin>{\>\>)|(?P<comment_end>\<\<})"
    + r")"
)


def _pymd_smart(state: StateInline, silent: bool) -> bool:
    match = PATTERN_PYMD_SMART.match(state.src[state.pos :])
    if not match:
        return False
    token = state.push("pymd_smart", "", 0)
    token.content = match.group()
    state.pos += match.end()
    return True


def _pymd_critic(state: StateInline, silent: bool) -> bool:
    match = PATTERN_PYMD_CRITIC.match(state.src[state.pos :])
    if not match:
        return False
    token = state.push("pymd_critic", "", 0)
    token.content = match.group()
    state.pos += match.end()
    return True


def pymd_noescape_plugin(md: MarkdownIt) -> None:
    # ----------------------------------------------------------------------- #
    # Use these methods to debug rule priority:
    # - md.inline.ruler.get_all_rules()
    # - md.inline.ruler.get_active_rules()
    # ----------------------------------------------------------------------- #
    # pymd_smart:
    # - putting at the end should be fine
    # - needs testing
    md.inline.ruler.push("pymd_smart", _pymd_smart)
    # ----------------------------------------------------------------------- #
    # pymd_critic:
    # - must be at least before `strikethrough` rule (if not even earlier!)
    # - needs testing
    md.inline.ruler.before("strikethrough", "pymd_critic", _pymd_critic)
    # ----------------------------------------------------------------------- #
