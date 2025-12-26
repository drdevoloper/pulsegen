class ContentExtractor:
    """
    Converts cleaned HTML blocks into structured documentation sections.
    """

    def __init__(self):
        self.heading_tags = ["h1", "h2", "h3"]

    def extract_sections(self, blocks):
        """
        Groups content blocks under headings to preserve hierarchy.
        """
        sections = []
        current_section = None

        for block in blocks:
            tag = block["tag"]
            text = block["text"]

            if tag in self.heading_tags:
                # Start a new section
                if current_section:
                    sections.append(current_section)

                current_section = {
                    "title": text,
                    "content": [],
                }
            else:
                if current_section:
                    current_section["content"].append(text)

        if current_section:
            sections.append(current_section)

        return sections
