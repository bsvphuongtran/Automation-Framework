import textwrap

import allure


def description_md(text: str):
    return allure.description(textwrap.dedent(text))
