Data annotation (CVAT)
======================

Current endpoint(s)
-------------------

* Per-user deployment created from the Dashboard.

Description
-----------

Computer Vision Annotation Tool deployed on dedicated resources (GPUs allowed), with annotation assistants such as Segment Anything.
The Nomad job is the official Docker Compose translated into 22 tasks (CVAT services, ClickHouse, Grafana, Postgres, Redis, Vector, ...)
plus sidecar tasks that restore and periodically back up annotations into the user storage (``ai4os-storage``).

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/infrastructure/nomad`, :doc:`/components/core/nextcloud` (backups), :doc:`/components/infrastructure/sidecar-tasks`.

Used by
^^^^^^^

* :doc:`/components/core/papi` (Deployments and Storage routers: lists/removes backups), :doc:`/components/core/dashboard`.

Deployment instructions
-----------------------

* https://github.com/ai4os/ai4os-cvat and https://github.com/ai4os/ai4os-cvat-backups
* CVAT: https://docs.cvat.ai

Additional configuration
------------------------

* Resources cannot be scaled by the user; UI credentials and the backup to restore are provided at deployment time.
