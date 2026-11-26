Nomad integration tests
=======================

Current endpoint(s)
-------------------

* No public endpoint. Runs periodically against the Nomad federation.

Description
-----------

Test suite (``ai4-nomad_tests``, based on the Nomad Python client) that checks that the federation and its nodes are configured correctly.
If an error is detected, the non-compliant node is marked as ineligible so no user jobs land on it until repaired. Checks:

* federation consistency (e.g. different datacenters do not serve the same domain),
* datacenter consistency (all clients serve the same domain, at least one Traefik system job),
* node configuration (drivers such as Docker, volume sizes, metadata: namespace and tags),
* node resources (RAM, disk, GPU detected), depending on the node purpose,
* ability to execute a demo CPU user job and reach its exposed endpoints.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/infrastructure/nomad`: queries the cluster and submits test jobs.

Used by
^^^^^^^

* :doc:`/components/infrastructure/nomad`: node eligibility flag consumed by PAPI constraints (:doc:`/components/core/papi`).

Deployment instructions
-----------------------

* Code: https://github.com/ai4os/ai4-nomad_tests
* Ran daily

Additional configuration
------------------------

* Requires a Nomad token with permissions to list nodes, mark them ineligible and run jobs on all namespaces.
