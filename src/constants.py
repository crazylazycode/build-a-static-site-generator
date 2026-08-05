from enum import Enum

EXTRACT_IMAGE_PATTERN = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"

EXTRACT_LINKS_PATTERN = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"


class BlockType(Enum):
    HEADING = "heading"
    PARAGRAPH = "paragraph"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"
    QUOTE = "quote"
    CODE = "code"
