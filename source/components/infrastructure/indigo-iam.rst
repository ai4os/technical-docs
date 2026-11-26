Infrastructure authentication (INDIGO IAM)
==========================================

Current endpoint(s)
-------------------

* https://aai.cloud.ai4eosc.eu/

Description
-----------

Identity and Access Management service of the PaaS layer (OIDC, SAML, X.509; group and attribute management; account linking; MFA).
Used by the PaaS orchestration tools. The software layer uses :doc:`/components/core/keycloak` instead.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/core/keycloak`: INDIGO IAM federates users from it (OpenID Connect).

Used by
^^^^^^^

* :doc:`/components/infrastructure/paas-orchestration`: authenticates operators/users.

Deployment instructions
-----------------------

* https://indigo-iam.github.io/docs/

Additional configuration
------------------------

* .. todo:: Document client registrations used by the Orchestrator Dashboard.
