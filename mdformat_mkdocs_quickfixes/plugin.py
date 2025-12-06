from typing import Mapping

from markdown_it import MarkdownIt
from mdformat.renderer import RenderContext, RenderTreeNode
from mdformat.renderer.typing import Render

from mdformat_mkdocs_quickfixes.mdit_plugins._pymd_noescape import pymd_noescape_plugin


def update_mdit(mdit: MarkdownIt) -> None:
    # strikethrough markdown-it extension is enabled, for example, by
    # mdformat-gfm and may conflict with pymdownx critic syntax handling if
    # proper parser rule ordering is not set in pymd_noescape_plugin
    mdit.enable("strikethrough")
    mdit.use(pymd_noescape_plugin)


def _render_unchanged(node: RenderTreeNode, context: RenderContext) -> str:
    # uncomment for visual inspection of detected tokens:
    # return "✅" + node.content + "🫠"
    return node.content


# A mapping from syntax tree node type to a function that renders it.
# This can be used to overwrite renderer functions of existing syntax
# or add support for new syntax.
RENDERERS: Mapping[str, Render] = {
    "pymd_smart": _render_unchanged,
    "pymd_critic": _render_unchanged,
}
