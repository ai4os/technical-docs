Docker registry (Harbor)
========================

Current endpoint(s)
-------------------

* https://registry.cloud.ai4eosc.eu (monitored by Upptime)
* Public mirror of the module images: https://hub.docker.com/u/ai4oshub (see :doc:`/components/external/dockerhub`).

Description
-----------

Harbor instance that hosts all the Docker images used by the platform, avoiding the Docker Hub free-tier limits. Projects:

* ``ai4os``: images of the platform components (PAPI, Dashboard, ...). Built with shared GitHub Actions templates or Jenkinsfiles.
* ``ai4os-hub``: images of the user AI modules built by the CI/CD pipeline (tags ``master`` and ``test`` per branch). Mirrored to Docker Hub.
* ``user-snapshots`` (private): one repository per user (named after the user UUID) with one tag per snapshot (named after the Nomad deployment UUID).

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/core/keycloak`: optional OIDC login.
* :doc:`/components/external/dockerhub`: replication/synchronization of ``ai4os-hub``.

Used by
^^^^^^^

* :doc:`/components/modules/cicd`: builds and pushes module images.
* :doc:`/components/infrastructure/nomad`: clients pull images (and run ``docuum`` to garbage-collect them).
* :doc:`/components/core/papi`: snapshot management; its own image is published here.
* :doc:`/components/infrastructure/oscar`: webhook-triggered pre-pull of module images.

Deployment instructions
-----------------------

* Upstream documentation: https://goharbor.io/docs/
* .. todo:: Link the internal deployment instructions.

Additional configuration
------------------------

* Robot accounts for CI (Jenkins, GitHub Actions) and for Nomad snapshot jobs.
* Snapshot size limits are enforced by PAPI (not by Harbor).
