Code quality (SonarQube)
========================

Current endpoint(s)
-------------------

* https://sonarcloud.io/

Description
-----------

Self-deployed SonarQube used across many platform components (PAPI, Dashboard, ...). Analyses are triggered on every code push and report code smells, bugs,
vulnerabilities, security hotspots, coverage and duplication.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* GitHub repositories of the platform components.

Used by
^^^^^^^

* Platform developers (:doc:`/development/contributing`).

Deployment instructions
-----------------------

* https://docs.sonarsource.com/sonarqube/

Additional configuration
------------------------

* Per-repository project and token configured in the GitHub workflows.
