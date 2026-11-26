import datetime

# -- Project information -----------------------------------------------------

project = 'AI4EOSC technical documentation'
copyright = f'{datetime.datetime.now().year}, AI4EOSC consortium'
author = 'AI4EOSC consortium'

version = ''
release = ''

# -- General configuration ---------------------------------------------------

extensions = [
    'sphinx.ext.todo',
    'sphinx.ext.autosectionlabel',
    'sphinx_design',
    'sphinx_copybutton',
    'sphinxcontrib.images',
]

autosectionlabel_prefix_document = True
todo_include_todos = True
copybutton_exclude = '.linenos, .gp, .go'

templates_path = []
source_suffix = ['.rst']
master_doc = 'index'
language = 'en'
exclude_patterns = []
pygments_style = 'sphinx'

# -- Options for HTML output -------------------------------------------------

html_theme = 'piccolo_theme'
html_theme_options = {
    "globaltoc_collapse": False,
    "show_theme_credit": False,
}
html_logo = "_static/images/ai4eosc/logo.png"
html_show_sourcelink = False
html_show_sphinx = False

html_static_path = ['_static']

html_css_files = [
    'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.7.2/css/all.min.css',
    'css/piccolo-custom.css',
]

html_js_files = [
    'js/custom.js',
]
