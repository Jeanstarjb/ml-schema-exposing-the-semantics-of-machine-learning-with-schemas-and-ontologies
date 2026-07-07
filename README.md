# ML-Schema: Exposing the Semantics of Machine Learning with Schemas and Ontologies

This repository contains the Python/PyTorch implementation of the concepts described in the paper **"ML-Schema: Exposing the Semantics of Machine Learning with Schemas and Ontologies"** by Gustavo Correa Publio et al. The ML-Schema provides a comprehensive ontology for representing machine learning concepts, enabling interoperability, interpretability, and standardization across platforms and workflows.

## Overview

### Core Concept

The ML-Schema is a **top-level ontology** designed to represent and exchange information about machine learning algorithms, datasets, and experiments. By using schemas and ontologies, the ML-Schema provides:
- A **canonical format** for describing machine learning workflows.
- **Interoperability** between different platforms and tools.
- Enhanced **interpretability** through the use of standardized semantics.
- **Extensibility**, allowing the schema to be tailored to specific domains or applications.

The ontology includes a structured set of:
- **Classes**: Definitions for machine learning entities (e.g., datasets, models, algorithms).
- **Properties**: Relationships and attributes associated with these entities.
- **Restrictions**: Constraints to enforce consistency and validity.

### Why ML-Schema?

The field of machine learning often lacks standardized formats for sharing and interpreting experimental setups, results, and workflows. ML-Schema addresses this gap by:
- Providing a **shared vocabulary** that bridges the gap between different tools and platforms.
- Mapping to domain-specific ontologies in machine learning and data mining to ensure seamless integration.
- Enabling **semantic representation** of machine learning entities, which can lead to better understanding and reproducibility.

## Repository Contents

This repository implements the core ideas of the ML-Schema paper using **Python** and **PyTorch**. The code is designed to demonstrate the practical application of ML-Schema concepts in machine learning workflows.

### Features

1. **Ontology Representation**:
   - Define machine learning entities (e.g., datasets, models) as classes.
   - Create relationships and dependencies between these entities.

2. **Workflow Interoperability**:
   - Represent machine learning experiments as structured workflows.
   - Facilitate the exchange of metadata between different tools.

3. **Extensibility**:
   - Extend the base schema to include custom domain-specific attributes.

4. **Validation**:
   - Enforce schema constraints to ensure consistency across workflows.

### Code Structure

The repository is organized as follows:

```
.
├── ml_schema/
│   ├── __init__.py         # Initialization of the ML-Schema module
│   ├── classes.py          # Definitions for ML-Schema classes (e.g., Dataset, Model, Algorithm)
│   ├── properties.py       # Relationships and attributes for ML entities
│   ├── workflow.py         # Representation of machine learning workflows
│   └── validation.py       # Schema validation utilities
├── examples/
│   ├── basic_workflow.py   # Example of representing a simple ML workflow
│   ├── custom_extension.py # Example of extending ML-Schema for a specific domain
│   └── validation_demo.py  # Example of schema validation in practice
├── requirements.txt        # List of Python dependencies
└── README.md               # Project documentation
```

### Getting Started

#### Prerequisites

- Python 3.7 or later
- PyTorch 1.10 or later
- Install required dependencies:
  ```bash
  pip install -r requirements.txt
  ```

#### Running Examples

1. **Basic Workflow Representation**:
   Run the `basic_workflow.py` script to see how a simple machine learning workflow can be represented using ML-Schema:
   ```bash
   python examples/basic_workflow.py
   ```

2. **Custom Schema Extension**:
   Extend the schema with domain-specific attributes using the `custom_extension.py` script:
   ```bash
   python examples/custom_extension.py
   ```

3. **Schema Validation**:
   Validate workflows and schemas using `validation_demo.py`:
   ```bash
   python examples/validation_demo.py
   ```

## How It Works

### Representing Machine Learning Entities

The `ml_schema/classes.py` module defines key machine learning entities such as:
- **Dataset**: Represents data used for training and evaluation.
- **Algorithm**: Describes machine learning algorithms and their configurations.
- **Model**: Represents trained machine learning models.

Each entity is associated with relevant properties (from `ml_schema/properties.py`) to provide a complete semantic description.

### Building Workflows

The `ml_schema/workflow.py` module allows you to create structured representations of machine learning workflows. These workflows define the sequence of operations (e.g., data preprocessing, model training) and their interdependencies.

### Validation

The `ml_schema/validation.py` module ensures that workflows and entities adhere to the schema's constraints. This helps maintain consistency and prevents errors during interoperability.

## Use Cases

1. **Interoperability**:
   Share machine learning workflows between different tools and platforms by adhering to the ML-Schema standard.

2. **Reproducibility**:
   Improve reproducibility of experiments by providing a semantic representation of workflows and configurations.

3. **Domain-Specific Extensions**:
   Customize the schema to include additional attributes relevant to specific use cases, such as bioinformatics or finance.

4. **Educational Tools**:
   Use ML-Schema as a teaching tool to introduce students to standardized machine learning concepts and workflows.

## Contributing

Contributions are welcome! If you'd like to contribute to this project, please follow these steps:
1. Fork the repository.
2. Create a new branch for your feature or bug fix.
3. Submit a pull request with a detailed description of your changes.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## References

- [ML-Schema Paper](https://arxiv.org/pdf/1807.05351v1)
- [W3C Machine Learning Schema Community Group](https://www.w3.org/community/ml-schema/)