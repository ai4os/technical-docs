Dynamic DNS (nsupdate)
======================

Current endpoint(s)
-------------------

* https://nsupdate.fedcloud.eu (external service operated by EGI)

Description
-----------

External dynamic DNS service used to manage the domain names of all platform components (e.g. ``dashboard.cloud.ai4eosc.eu``). It is not an AI4EOSC component.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* None (external).

Used by
^^^^^^^

* All components with a public domain; mandatory step when onboarding a new gateway (:doc:`/howtos/support-new-project`).

Deployment instructions
-----------------------

* https://nsupdate.fedcloud.eu

Additional configuration
------------------------

* Create the new domain (e.g. ``ai4life.cloud.ai4eosc.eu``) and point it to the IFCA reverse proxy (:doc:`/components/services/haproxy`).
