from src.block_markdown import block_to_block_type, markdown_to_blocks
from src.constants import BlockType
from src.htmlnode import HtmlNode
from src.inline_markdown import text_to_textnode
from src.parentnode import ParentNode
from src.textnode import TextNode, TextType, text_node_to_html_node


def text_to_children(text: str) -> list[HtmlNode]:
    text_nodes = text_to_textnode(text)
    children = []
    for text_node in text_nodes:
        html_node = text_node_to_html_node(text_node)
        children.append(html_node)
    return children


def paragraph_to_html_node(block: str) -> HtmlNode:
    lines = block.split("\n")
    paragraph_text = " ".join(line.strip() for line in lines)
    return ParentNode("p", text_to_children(paragraph_text))


def heading_to_html_node(block: str) -> HtmlNode:
    level = 0
    for ch in block:
        if ch == "#":
            level += 1
        else:
            break
    if level + 1 >= len(block):
        raise ValueError(f"invalid heading level: {level}")
    heading_text = block[level + 1 :]
    return ParentNode(f"h{level}", text_to_children(heading_text))


def code_to_html_node(block: str) -> HtmlNode:
    if not block.startswith("```") or not block.endswith("```"):
        raise ValueError("invalid code block")
    text = block[3:-3]
    if text.startswith("\n"):
        text = text.removeprefix("\n")
    code_html_node = text_node_to_html_node(TextNode(text, TextType.TEXT))
    code_node = ParentNode("code", [code_html_node])
    return ParentNode("pre", [code_node])


def quote_to_html_node(block: str) -> HtmlNode:
    lines = block.split("\n")
    new_lines = []
    for line in lines:
        if not line.startswith(">"):
            raise ValueError("invalid quote block")
        new_lines.append(line.lstrip(">").strip())
    quote_text = " ".join(new_lines)
    return ParentNode("blockquote", text_to_children(quote_text))


def ordered_list_to_html_node(block: str) -> HtmlNode:
    items = block.split("\n")
    list_items = []
    for item in items:
        text = item.split(". ", 1)[1]
        list_items.append(ParentNode("li", text_to_children(text)))
    return ParentNode("ol", list_items)


def unordered_to_html_node(block: str) -> HtmlNode:
    items = block.split("\n")
    list_items = []
    for item in items:
        text = item[2:]
        list_items.append(ParentNode("li", text_to_children(text)))
    return ParentNode("ul", list_items)


def markdown_to_html_node(markdown: str) -> HtmlNode:
    blocks = markdown_to_blocks(markdown)
    children = []

    for block in blocks:
        block_type = block_to_block_type(block)

        match block_type:
            case BlockType.PARAGRAPH:
                children.append(paragraph_to_html_node(block))
            case BlockType.HEADING:
                children.append(heading_to_html_node(block))
            case BlockType.CODE:
                children.append(code_to_html_node(block))
            case BlockType.QUOTE:
                children.append(quote_to_html_node(block))
            case BlockType.ORDERED_LIST:
                children.append(ordered_list_to_html_node(block))
            case BlockType.UNORDERED_LIST:
                children.append(unordered_to_html_node(block))
            case _:
                raise ValueError("invalid block type")

    return ParentNode("div", children)
