import os

from markdown_to_html import markdown_to_html_node


def get_file_content(file_path: str) -> str:
    content = ""
    with open(file_path, "r") as file:
        content = file.read()
    return content


def extract_title(md: str) -> str:
    lines = md.split("\n")
    for line in lines:
        if line.startswith("# "):
            return line[2:]
    raise ValueError("no title found")


def generate_page(
    from_path: str,
    template_path: str,
    dest_path: str,
    basepath: str = "/",
):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    markdown_content = get_file_content(from_path)
    template_content = get_file_content(template_path)
    html_content = markdown_to_html_node(markdown_content).to_html()

    title = extract_title(markdown_content)

    template_content = template_content.replace("{{ Title }}", title)
    template_content = template_content.replace("{{ Content }}", html_content)
    template_content = template_content.replace('href="/', f'href="{basepath}')
    template_content = template_content.replace('src="/', f'src="{basepath}')

    dest_dir_path = os.path.dirname(dest_path)
    if dest_dir_path != "":
        os.makedirs(dest_dir_path, exist_ok=True)
    with open(dest_path, "w") as file:
        file.write(template_content)


def generate_pages_reursive(
    dir_path_content: str,
    template_path: str,
    dest_dir_path: str,
    basepath: str = "/",
):
    for filename in os.listdir(dir_path_content):
        from_path = os.path.join(dir_path_content, filename)
        to_path = os.path.join(dest_dir_path, filename)

        if os.path.isfile(from_path) and filename.endswith(".md"):
            html_filename = filename[:-3] + ".html"
            dest_file_pathh = os.path.join(dest_dir_path, html_filename)
            generate_page(from_path, template_path, dest_file_pathh, basepath)
        else:
            generate_pages_reursive(from_path, template_path, to_path, basepath)
