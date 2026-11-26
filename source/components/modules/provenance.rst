Provenance
==========

Current endpoint(s)
-------------------

* Viewer: https://provenance.cloud.ai4eosc.eu/?applicationId=<module-name> (e.g. ``ai4os-demo-app``)
* RDF file: https://provenance.cloud.ai4eosc.eu/rdf?applicationId=<module-name>

Description
-----------

Builds W3C PROV semantic graphs describing how a module was trained. Fragments are gathered after each CI/CD run from: module metadata
(including dataset DOI), hardware usage of the training deployment (PAPI), training metrics (MLflow), build information (Jenkins) and
energy/carbon measurements. JSON fragments are stored in PostgreSQL (Spring API) and converted to RDF with RML rules (Turtle) executed by CARML.

The interactive viewer (TypeScript, React, D3.js) is embedded in the Dashboard and includes an MCP server with two tools (get the ontology, get the
RDF file) so that users can ask questions about the graph to the platform LLM.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/modules/ai4-metadata`, :doc:`/components/core/papi` (deployment history through a master token), :doc:`/components/mlops/mlflow` (global read-only user), :doc:`/components/modules/cicd`.
* :doc:`/components/genai/llm-gateway`: answers natural-language questions.

Used by
^^^^^^^

* :doc:`/components/modules/cicd`: triggers the provenance workflow.
* :doc:`/components/core/dashboard`: embeds the viewer.

Deployment instructions
-----------------------

* Code: https://github.com/ai4os/ai4-provenance
* RML/CARML: https://github.com/carml/carml

Additional configuration
------------------------

* The scientist decides what enters the chain by providing the deployment UUID and/or the MLflow run UUID in the module metadata.
* Known limitation: multi-model pipelines and federated learning are not covered yet.
