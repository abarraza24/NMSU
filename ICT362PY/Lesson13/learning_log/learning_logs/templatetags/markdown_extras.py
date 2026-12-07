import markdown
import nh3

from django import template
from django.utils.safestring import mark_safe


register = template.Library()


@register.filter
def markdown_entry(text):
    """Convert an entry's Markdown to safe HTML."""

    html = markdown.markdown(
        text or "",
        extensions=[
            "fenced_code",
            "sane_lists",
            "nl2br",
        ]
    )

    clean_html = nh3.clean(html)

    return mark_safe(clean_html)