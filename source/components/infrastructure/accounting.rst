Accounting
==========

Current endpoint(s)
-------------------

* No endpoint. Scripts run in the same host as PAPI and expose their output through a mounted volume.

Description
-----------

Scripts (``ai4-accounting``) that monitor usage of the Nomad federation. They take six daily snapshots of the user jobs of all namespaces
and a second script interpolates the in-between usage, handling edge cases (misformatted, redeployed and failed jobs).
Aggregated CPU, GPU, RAM and disk usage between two dates is computed per namespace or per user.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/infrastructure/nomad`: full job information of every namespace.

Used by
^^^^^^^

* :doc:`/components/core/papi`: ``/deployments/stats/user`` and the historical records used for deleted deployments.
* :doc:`/components/core/dashboard`: statistics section (through PAPI).
* :doc:`/components/modules/provenance`: historical deployment information through PAPI.

Deployment instructions
-----------------------

* Code: https://github.com/ai4os/ai4-accounting

Additional configuration
------------------------

* The output directory must be mounted into the PAPI container (see :doc:`/components/core/papi`).
* Jobs are intentionally not purged immediately after deletion so they appear in the accounting logs.
