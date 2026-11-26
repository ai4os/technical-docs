DEEPaaS API
===========

Current endpoint(s)
-------------------

* Runs inside every module deployment (training, inference, try-me), exposed through the Traefik endpoint of the deployment.
* Also served by serverless runs through ``deepaas-cli predict`` (DEEPaaS >= 2.5) in OSCAR.

Description
-----------

Common API that wraps every AI module. Routes: metadata retrieval (package metadata + AI4EOSC metadata), training (launch/list/stop), inference
(files + parameters; JSON or file output) and model warming (load the model at deployment time).
Modules implement ``api.py`` (input schemas with ``webargs``, output JSON schema validation) and register an entry point in the Python package configuration.

Enables generic tooling: automatic UI, serverless endpoints, pipelines, provenance and external catalog connectors.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* The module code (``api.py``).

Used by
^^^^^^^

* :doc:`/components/modules/deepaas-ui`: builds a Gradio UI from the inference routes.
* :doc:`/components/infrastructure/oscar`: ``deepaas-cli predict`` in service scripts.
* :doc:`/components/infrastructure/nomad`: persistent, try-me and batch deployments launch it.
* :doc:`/components/tools/ai4life-connector`: implements the API for AI4Life models.
* :doc:`/components/core/papi`: DEEPaaS endpoint reachability is checked when describing deployments.

Deployment instructions
-----------------------

* Code: https://github.com/ai4os/DEEPaaS
* Reference implementation: https://github.com/ai4os-hub/ai4os-demo-app (``api.py``)

Additional configuration
------------------------

* Entry point in ``pyproject.toml``/``setup.cfg`` pointing to the module ``api.py``.
* Module images should include ``deep-start`` scripts (see :doc:`/components/modules/module-templates`).
