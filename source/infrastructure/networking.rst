Networking and domains
======================

DNS
---

Domain names are managed with the external :doc:`nsupdate service </components/services/nsupdate-dns>`. Production components use ``*.cloud.ai4eosc.eu`` and ``*.services.ai4os.eu``;
development ones use ``*.dev.ai4eosc.eu``. Communities have their own domains (e.g. ``dashboard.cloud.imagine-ai.eu``).

Reverse proxy
-------------

* :doc:`HAProxy at IFCA </components/services/haproxy>` for platform services.
* One Traefik instance per Nomad datacenter for user deployments (:doc:`/components/infrastructure/nomad`).

TLS certificates
----------------

Generated automatically (Let's Encrypt) by the IFCA proxy when a new domain is added. PAPI also needs the client certificates of the Nomad server.

Firewall and ports
------------------

* https://github.com/ai4os/ai4-ansible/tree/master/docs