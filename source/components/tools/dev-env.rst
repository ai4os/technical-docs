Development environment
=======================

Current endpoint(s)
-------------------

* Per-user deployment created from the Dashboard (Tools catalog or any trainable module); URL provided in the deployment details.

Description
-----------

Ready-to-use cloud development environment with several versions of TensorFlow and PyTorch, plain Ubuntu and NVIDIA CUDA flavors, GPU support and
the user storage mounted with Rclone under ``/storage``. IDE options: VS Code (code-server), JupyterLab and the OpenCode web UI.
Endpoints are password-protected. A code assistant (OpenCode, OpenChamber extension in VS Code) is preconfigured to use the platform LLMs.

Images are built by Jenkins.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/infrastructure/nomad`: runs as a user job.
* :doc:`/components/core/nextcloud` / :doc:`/components/infrastructure/sidecar-tasks`: storage and datasets.
* :doc:`/components/core/vault`: user secrets (credentials, password).
* :doc:`/components/mlops/mlflow`: MLflow credentials injected as environment variables.
* :doc:`/components/genai/llm-gateway`: code assistant.

Used by
^^^^^^^

* Module developers; :doc:`/components/modules/module-templates` projects are initialized here.
* :doc:`/components/core/papi`: Deployments router.

Deployment instructions
-----------------------

* Code: https://github.com/ai4os/ai4os-dev-env

Additional configuration
------------------------

* Same configuration template as standard modules (general, hardware, storage). Users can snapshot a deployment to resume work later.
