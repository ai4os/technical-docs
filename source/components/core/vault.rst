Secrets manager (Vault)
=======================

Current endpoint(s)
-------------------

* https://secrets.services.ai4os.eu:8200 (monitored by Upptime)
* Hosted at IISAS.

Description
-----------

HashiCorp Vault instance that stores user secrets, encrypted and access-controlled. Secrets are injected at runtime into the deployments
that need them and are not exposed to other users or components.

Layout: ``<user-uuid>/<VO>/`` and, inside each VO folder:

* ``services/``: tokens of linked services, internal (Nextcloud storage, MLflow) or external (external storages, HuggingFace).
* ``deployments/<deployment-uuid>/``: secrets tied to a deployment (e.g. client authentication tokens of a federated learning server).

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/core/keycloak`: JWT login of users (through PAPI).

Used by
^^^^^^^

* :doc:`/components/core/papi`: creates/reads/deletes secrets and generates long-lived tokens from a user JWT.
* :doc:`/components/infrastructure/nomad`: PAPI injects the secrets into the job definitions; development environments read user secrets.
* :doc:`/components/tools/federated-learning`: the Flower/NVFlare server reads client tokens using a long-lived Vault token.
* :doc:`/components/mlops/mlflow`: MLflow user credentials are stored here.

Deployment instructions
-----------------------

* Upstream documentation: https://developer.hashicorp.com/vault
* .. todo:: Link the internal deployment instructions (policies, auth methods, JWT role configuration).

Additional configuration
------------------------

* JWT auth method trusting Keycloak; PAPI enforces the base path from user UUID and VO.
* Python client used by PAPI: ``hvac``.
