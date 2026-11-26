Environmental footprint (Wattnet and GreenDIGIT)
================================================

Current endpoint(s)
-------------------

* Wattnet: https://wattnet.eu (external service)
* GreenDIGIT project: https://greendigit-project.eu

Description
-----------

* **Per-job monitoring**: GreenDIGIT stack (based on Scaphandre) measures power, energy, carbon and water of each deployment in real time;
  the information is included in the provenance chain.
* **Grid signals**: Wattnet provides carbon (gCO2eq/kWh) and water (L/kWh) footprint time series (past, present, forecast) per datacenter coordinates
  (GreenDIGIT EIMPS metrics publication system).
* **Smart scheduling**: PAPI combines these signals with each datacenter PUE (CSV under ``/var``) to compute Nomad affinities (0 for the highest footprint, 100 for the lowest, linear in-between).

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* External Wattnet/GreenDIGIT services.

Used by
^^^^^^^

* :doc:`/components/core/papi` (Stats router and affinities), :doc:`/components/infrastructure/nomad` (scheduling), :doc:`/components/core/dashboard` (footprint tab), :doc:`/components/modules/provenance`.

Deployment instructions
-----------------------

* Scaphandre: https://github.com/hubblo-org/scaphandre
* .. todo:: Link the internal instructions on how Scaphandre is deployed on the Nomad clients.

Additional configuration
------------------------

* Datacenter coordinates and PUE are hardcoded in PAPI (``/var``); datacenters outside Europe receive default values.
