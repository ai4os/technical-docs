Module templates hub
====================

Current endpoint(s)
-------------------

* https://templates.cloud.ai4eosc.eu

Description
-----------

Cookiecutter-based templates with a questionnaire UI that generate a complete, platform-compliant project: Python packaging (TOML), DEEPaaS
configuration, metadata file, Jenkins/tox files and Dockerfile. Flavors:

* **minimal**: minimum requirements to integrate custom code.
* **child-module**: fine-tuning of an existing module (no code folders; code is inherited from the parent).
* **advanced**: opinionated structure (reports, notebooks) with extra tools such as DVC.

``deep-start`` scripts are included in module images: they launch the DEEPaaS API and detect/install the requested IDE (JupyterLab, VS Code, OpenCode).

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/modules/deepaas`, :doc:`/components/modules/ai4-metadata`, :doc:`/components/modules/cicd`: the generated files have to be compatible with them.

Used by
^^^^^^^

* Module developers, typically from the :doc:`/components/tools/dev-env`.
* :doc:`/components/modules/module-catalog`: generated projects are meant to be registered there.

Deployment instructions
-----------------------

* Templates: https://github.com/ai4os/ai4-template (minimal), https://github.com/ai4os/ai4-template-child, https://github.com/ai4os/ai4-template-adv
* Startup scripts: https://github.com/ai4os/deep-start
* Cookiecutter: https://cookiecutter.readthedocs.io
* https://github.com/m-team-kit/cookiecutter-web

Additional configuration
------------------------

* Template changes must keep the metadata schema version (``metadata_version``) in sync with :doc:`/components/modules/ai4-metadata`.
