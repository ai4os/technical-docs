Monitoring and alerting
=======================

Metrics
-------

* **Usage accounting**: :doc:`/components/infrastructure/accounting` (six daily Nomad snapshots) and the cluster statistics computed by PAPI (:doc:`/components/core/papi`).
* **Energy and carbon**: per-job measurements and datacenter grid signals (:doc:`/components/services/wattnet-greendigit`).
* **Serverless**: kube-state-metrics, GoAccess and Prometheus in OSCAR (:doc:`/components/infrastructure/oscar`).
* **Web analytics**: :doc:`/components/services/plausible`.

Health checks
-------------

* :doc:`Nomad integration tests </components/infrastructure/nomad-tests>` (periodic; ineligible nodes are excluded from scheduling).
* PAPI test suite as a daily global integration check (:doc:`/development/testing`).
* :doc:`Upptime status page </components/services/status>` for endpoint reachability.
* Nomad self-healing (heartbeats, leader election).

Alerts
------

* Downtime and maintenance notices are published as issues in the status repository and displayed in the Dashboard.
* OSCAR acceptance tests use the Robot framework.
* Issues are opened when GitHub action fail

Support
-------

* User issues: :doc:`/components/services/helpdesk` and :doc:`/components/services/community`.
