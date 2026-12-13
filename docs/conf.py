# Configuration file for the Sphinx documentation builder.
#
# Full list of options:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Path setup --------------------------------------------------------------
import os
import sys

# the package pyams-lib is installed with pip (see requirements.txt); the lines below
# only matter when the sources of the package are next to the documentation
sys.path.insert(0, os.path.abspath('.'))
sys.path.insert(0, os.path.abspath('..'))


# -- Project information -----------------------------------------------------

project = 'PyAMS'
copyright = '(c) 2019-2026, PyAMS'
author = 'd.fathi'

# The full version, including alpha/beta/rc tags
# version of the pyams-lib package documented here (see PyPI)
release = '0.9.0'
version = '0.9.0'


# -- General configuration ---------------------------------------------------

extensions = ['sphinx.ext.autodoc',
              'sphinx.ext.napoleon',
              'sphinx.ext.autosectionlabel',
              'sphinx.ext.mathjax',
              'sphinx_rtd_theme',
              'sphinx_math_dollar']
# 'sphinx_panels' was removed: it is no longer maintained, it does not work
# with recent Sphinx versions and no page of this documentation uses it.

# Make section labels unique (every model page has "Parameters", ...).
autosectionlabel_prefix_document = True
suppress_warnings = ['autosectionlabel.*']

# autodoc imports the installed package pyams-lib (needs numpy; matplotlib is only used to plot)
autodoc_mock_imports = ['matplotlib']
autodoc_member_order = 'bysource'

# math: $...$ for inline formulas (sphinx_math_dollar), \( \) and \[ \] too.
mathjax3_config = {
    'tex': {
        'inlineMath': [['$', '$'], ['\\(', '\\)']],
        'displayMath': [['$$', '$$'], ['\\[', '\\]']],
        'processEscapes': True,
    },
}
# Add any paths that contain templates here, relative to this directory.
templates_path = []

# Patterns to ignore when looking for source files.
# (the example scripts in examples/*.py are only used by literalinclude)
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']


# -- Options for HTML output -------------------------------------------------

html_theme = 'sphinx_rtd_theme'

html_static_path = ['_static']
html_css_files = ['custom.css']
html_logo = "logo.png"
html_favicon = "logo.png"
html_theme_options = {
    "navigation_depth": 5,
    "collapse_navigation": True,
    "logo_only": True,
}

html_show_sourcelink = False
highlight_language = 'none'    # plain '::' blocks hold diagrams and text; code uses code-block

html_context = {
    "display_github": True,
    "github_user": "d-fathi",
    "github_repo": "docs",
    "github_version": "main",
    "conf_py_path": "/docs/",
    "pypi_project": "https://pypi.org/project/pyams-lib/"
}
