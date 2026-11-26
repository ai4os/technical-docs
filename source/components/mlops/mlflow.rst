Experiment tracking (MLflow)
============================

Current endpoint(s)
-------------------

* AI4EOSC: https://mlflow.cloud.ai4eosc.eu (sign-up at ``/signup``)
* iMagine: https://mlflow.cloud.imagine-ai.eu
* Hosted at INCD.

Description
-----------

Platform-wide MLflow tracking server (tracking server, artifact store, model registry) with a custom authentication GUI integrated with the platform
authentication. Credentials are stored in Vault and injected into deployments. A global read-only user lets the provenance component read any
experiment (permissions granted by database triggers). Automatic backups of the user (SQLite) and artifact (Postgres) databases.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/core/keycloak` (login), :doc:`/components/core/vault` (user credentials).

Used by
^^^^^^^

* User deployments (modules, :doc:`/components/tools/dev-env`): log metrics, parameters and model weights.
* :doc:`/components/modules/provenance`: reads training runs.
* :doc:`/components/core/dashboard`: shows the MLflow credentials in the profile.
* :doc:`/components/modules/cicd`: selects best models from the registry (planned; extending MLflow into a full model registry is future work).

Deployment instructions
-----------------------

* Code and customizations: https://github.com/ai4os/ai4-mlops
* MLflow: https://mlflow.org/docs/latest/

Additional configuration
------------------------

* Modules read the credentials from environment variables (e.g. in ``train_runfile.py`` of the image classifier).
