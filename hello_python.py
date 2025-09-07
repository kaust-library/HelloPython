import marimo

__generated_with = "0.14.17"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    # Intoduction to Python with Marimo

    Python was created by [Guido Van Rossum](https://gvanrossum.github.io/) in late 1980s for the experimental [Amoeba operating system](<https://en.wikipedia.org/wiki/Amoeba_(operating_system)>). The version 1.0 of Python was released in 1994. Version 2.0 was release in October 2000, and version 3 was released in December 2008 to fix many design problems with the language. One of the major issues was that version 3 was mostly incompatible with version 2, and, therefore, it broke many scripts in Python 2. The name comes from the BBC TV show [Monty Python's Flying Circus](https://en.wikipedia.org/wiki/Monty_Python%27s_Flying_Circus).

    ## Installation

    This document requires a few packages:

    1. Python,
    2. UV,
    3. Marimo.

    ## Python

    Depending on the operating system Python is probably already installed: Linux and MacOS. On Windows there are at least a couple of ways to install Python: via Microsoft Store or via executable downloaded from the [Python website](https://www.python.org/).

    ## UV

    UV is new Python tool for [package and project management](https://docs.astral.sh/uv/). It replaces several other tools: A single tool to replace pip, pip-tools, pipx, poetry, pyenv, twine, virtualenv, and more.
    """
    )
    return


@app.cell
def _():
    import this
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
