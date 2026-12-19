"""Copy for the About section."""

from portfolio.data.models import AboutBlock

ABOUT_BLOCKS = [
    AboutBlock("**Hi! I'm Nadeem.**", lead=True),
    AboutBlock(
        """
        A 20-year-old Computer Engineering student at McGill with a strong interest in systems programming, automation,
        and software development. More than any specific domain, what drives me is a desire to understand how systems
        actually work, and how to make them simpler, more reliable, and easier to use.
        """
    ),
    AboutBlock("**This mindset shapes how I approach problem solving.**", lead=True),
    AboutBlock(
        """
        Using the popular language or framework doesn't always translate to solving a problem at hand. My design approach
        often involves learning unconventional, often gnarly, tools to build and deploy software to better meet stakeholder needs.
        """
    ),
    AboutBlock(
        """
        Whether it means learning a new language that transpiles to memory-safe C, or developping full-stack web apps using
        pure python, my curiosity for new technologies is fueled by one question,
        """
    ),
    AboutBlock("**What is the path of least resistence?**", lead=True),
    AboutBlock(
        """
        i.e. choosing designs that reduce friction for users, developers, and the system itself, even if they’re unconventional.
        """
    ),
]
