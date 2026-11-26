# AI4EOSC technical documentation

> ⚠️ Keep in mind that this documentation is likely outdated and does not reflect the latest state of the platform.

Technical documentation of the AI4EOSC platform (architecture, components, deployment, operations and development).
It complements the [user documentation](../ai4-docs).

## Build

```bash
pip install -r requirements.txt
make html
```

The output is generated in `build/html`.

An initial version of these docs was generated based on a set of "trusted sources".
Those were (in priority order, in case conflicts arose due to outdated information in the sources):

* the platform user documentation
* the Upptime configuration, for the endpoints
* Ignacio Heredia's PhD Thesis
* the AI4EOSC paper
* the C4 architecture
