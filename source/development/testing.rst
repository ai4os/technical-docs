Testing
=======

Unit tests
----------

* Modules: user-defined Pytest tests executed in CI/CD (:doc:`/components/modules/cicd`).
* Dashboard: Jest (unit) and Cypress (end-to-end).

Integration tests
-----------------

* **PAPI test suite** (``tests/``): segregated by router, run together through ``main.py``. They mimic user workflows, e.g. for module deployments: create, list, fetch details, check the module is not
  listed as a tool, delete, list again, and read the historical record (to keep the provenance connector working). As PAPI touches every component, a passing run validates the surrounding ecosystem.
* **Nomad tests**: :doc:`/components/infrastructure/nomad-tests`.
* **Reference module**: ``ai4os-demo-app`` exercises all module features; a pipeline that handles it is likely to handle any module.

End-to-end tests
----------------

* OSCAR: Robot framework acceptance tests.
* Dashboard: Cypress.
