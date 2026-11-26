Drift monitoring (Driftwatch)
=============================

Current endpoint(s)
-------------------

* https://drift-watch.cloud.ai4eosc.eu
* Older documents mention ``driftwatch.dev.ai4eosc.eu`` (outdated).

Description
-----------

Client-server drift monitoring. The client lives inside the AI module: a drift detector (Alibi-detect, Evidently or Frouros) trained on clean and faulty data
produces per-sample metrics (e.g. p-values) that are sent to the server, which stores them and shows them as time series filtered by tags.
Drift samples can be stored in the user storage so that the data causing the drift can be inspected. Works for modules deployed in Nomad and OSCAR.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* MyToken (long-lived tokens for client authentication), :doc:`/components/core/nextcloud` (sample storage).

Used by
^^^^^^^

* Deployed modules (:doc:`/components/infrastructure/nomad`, :doc:`/components/infrastructure/oscar`): send metrics.
* :doc:`/components/core/dashboard`: drift status notifications.
* :doc:`/components/modules/cicd`: drift triggering retraining pipelines (planned).

Deployment instructions
-----------------------

* Code: https://github.com/ai4os/ai4-mlops
* Frouros library: https://github.com/IFCA-Advanced-Computing/frouros
* MyToken: https://mytok.eu

Additional configuration
------------------------

* Modules need their own trained detector; see the user documentation on drift watch and the ``obsea-fish-detection`` ``drift-camera`` example branch.
