Docker Hub
==========

Current endpoint(s)
-------------------

* https://hub.docker.com/u/ai4oshub

Description
-----------

Public mirror of the module images built by CI/CD (also queried to list the available image tags of a module).

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/core/harbor`: replication source.

Used by
^^^^^^^

* :doc:`/components/core/papi` (Docker tags and image URL in metadata), external clouds (:doc:`/components/external/egi-infrastructure-manager`, :doc:`/components/external/eosc-eu-node`).

Deployment instructions
-----------------------

* Replication configured in Harbor: https://goharbor.io/docs/

Additional configuration
------------------------

* None.
