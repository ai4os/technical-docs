AI pipelines (AI4Compose)
=========================

Current endpoint(s)
-------------------

* Node-RED ("Flows") instances: created on demand in the OSCAR platform; the shared development instance is https://forge.flows.dev.ai4eosc.eu
* Elyra: integrated in EGI Notebooks (https://notebooks.egi.eu).

Description
-----------

Visual composition of AI inference pipelines by chaining OSCAR services and auxiliary nodes:

* **Node-RED**: custom nodes to call OSCAR clusters (OSCAR >= v3.6.5 can deploy Node-RED instances).
* **Elyra**: Jupyter-based pipeline editor with the AI4Compose custom nodes.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/infrastructure/oscar`: invokes services and triggers inference; Node-RED instances are created by OSCAR.
* Custom node repositories (Node-RED library and ``ai4-compose`` GitHub repo).

Used by
^^^^^^^

* End users composing multi-model pipelines.

Deployment instructions
-----------------------

* Code and custom nodes: https://github.com/ai4os/ai4-compose
* Node-RED guide: https://github.com/ai4os/ai4-compose/blob/main/node-red/README.md
* Elyra guide: https://github.com/ai4os/ai4-compose/blob/main/elyra/README.md
* OSCAR Node-RED integration: https://docs.oscar.grycap.net/latest/integration-node-red

Additional configuration
------------------------

* Elyra requires an OSCAR token/refresh token; inside EGI Notebooks the token is preconfigured (``TOKEN_FILE_PATH`` only needed elsewhere).
