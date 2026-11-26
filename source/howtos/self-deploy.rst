Self-deployment options
=======================

There are currently two options to self-deploy.

Minimal self-deployment
-----------------------

In the minimal setup, **trusted actors** can self-deploy some of the platform components while relying on other components deployed by the AI4EOSC platform itself.

In this case, you can deploy one or more of the following components.

* :doc:`Dashboard <../components/core/dashboard>`: while leveraging the AI4EOSC API to manage deployments
* :doc:`Storage <../infrastructure/storage-providers>`: while leveraging the AI4EOSC API to connect it to your deployments
* :doc:`Nomad resources <../components/infrastructure/nomad>`: in this case, you can bring your own cloud resources to join them to the common pool, and optionally have them used by your own community


Full self-deployment
--------------------

In the full self-deployment option, you need to deploy every component of the platform (at least the core ones).

Since the component dependency graph is complex, we recommend starting by deploying the dashboard, then the API and keep following the dependencies from there on.

The internal configuration of many components is not always completely documented in this documentation (or in the linked GitHub repo) so you might need to contact platform maintainers for additional info.
