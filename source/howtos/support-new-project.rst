Support a new project
=====================

Steps required to onboard a new project (community gateway).

Authentication
--------------

* Option 1: create a new group in :doc:`Keycloak </components/core/keycloak>` (e.g. ``vo.ai4life.eu``).
* Option 2: federate the project authentication in Keycloak.
* Create the role mappings (``access:<vo>:<level>``).

Domain and proxy
----------------

* Create the domain in :doc:`nsupdate </components/services/nsupdate-dns>` (e.g. ``https://ai4life.cloud.ai4eosc.eu``).
* Add it to the IFCA :doc:`proxy </components/services/haproxy>` (certificates are generated automatically).
* Add it to the Keycloak Dashboard client.

Nomad namespace and nodes
-------------------------

* Create a new Nomad namespace (e.g. ``ai4life``).
* Add Nomad CPU/GPU nodes supporting the namespace (see :doc:`/infrastructure/datacenters`).

Platform API (PAPI)
-------------------

* Adapt :doc:`PAPI </components/core/papi>` configuration to support the new VO (``/etc/main.yaml`` endpoints, limits).

Dedicated Dashboard
-------------------

* Deploy a dedicated :doc:`Dashboard </components/core/dashboard>` in the target domain (theme, links, catalog subset).

OSCAR (optional)
----------------

* Adapt :doc:`OSCAR </components/infrastructure/oscar>` to support the new VO (a dedicated cluster can be created).

Documentation
-------------

* Add the new dashboard to the user documentation and to :doc:`/architecture/gateways`.

Onboarding checklist
--------------------

* [ ] Keycloak group and mappings
* [ ] DNS, proxy and Keycloak client
* [ ] Nomad namespace and nodes
* [ ] PAPI configuration
* [ ] Dashboard deployed
* [ ] (Optional) OSCAR
* [ ] Documentation
