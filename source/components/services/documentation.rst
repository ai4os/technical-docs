Documentation
=============

Current endpoint(s)
-------------------

* User documentation: https://docs.ai4eosc.eu (monitored by Upptime)
* Source: https://github.com/ai4os/ai4-docs
* Technical documentation: this site.

Description
-----------

Sphinx user documentation (Piccolo theme). Maintained manually: every tutorial is periodically validated by running it.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/genai/genai-chat`: assistant agent id embedded in the build (``conf.py``).

Used by
^^^^^^^

* :doc:`/components/genai/ai-assistant`: scraped for RAG embeddings.
* :doc:`/components/core/dashboard`: community dashboards link to the documentation.

Deployment instructions
-----------------------

* ``make html`` in the repository; requirements in ``requirements.txt``.
* deployed in ReadTheDocs: https://about.readthedocs.com/

Additional configuration
------------------------

* The repository contains ``check_docs_agent.py`` and ``check_links.py`` helper scripts.
