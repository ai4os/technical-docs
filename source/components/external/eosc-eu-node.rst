EOSC EU Node
============

Current endpoint(s)
-------------------

* https://open-science-cloud.ec.europa.eu (Tools Hub: https://open-science-cloud.ec.europa.eu/resources/tools)

Description
-----------

Digital portal of the European Open Science Cloud. Two supported ways of deploying a module there:

* **Container** (OKD-based): fast, no access to the execution environment. Tool "AI4EOSC Module Container".
* **Virtual machine** (OpenStack-based): slower, full access. Tool "AI4EOSC Module VM".

EU Node resources have also been used as an additional Nomad datacenter and to host LLMs in the federated LLM service. The platform access levels follow the EU Node access policies.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/external/dockerhub` (images), TOSCA templates.

Used by
^^^^^^^

* End users deploying modules; :doc:`/components/infrastructure/nomad` and :doc:`/components/genai/llm-gateway` (resource provider).
* :doc:`/components/core/keycloak`: access levels aligned with the EU Node policies.

Deployment instructions
-----------------------

* TOSCA templates: https://github.com/grycap/tosca (``eosc_lot1`` branch)
* Access policy: https://open-science-cloud.ec.europa.eu/about/access-policy

Additional configuration
------------------------

* None.
