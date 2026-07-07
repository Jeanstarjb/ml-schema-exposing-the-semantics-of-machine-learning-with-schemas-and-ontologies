import json
import torch
import numpy as np

class MLSchema:
    def __init__(self):
        self.schema = {
            "Algorithm": {},
            "Dataset": {},
            "Experiment": {}
        }

    def add_algorithm(self, name, description, hyperparameters):
        self.schema["Algorithm"][name] = {
            "description": description,
            "hyperparameters": hyperparameters
        }

    def add_dataset(self, name, description, features, labels):
        self.schema["Dataset"][name] = {
            "description": description,
            "features": features,
            "labels": labels
        }

    def add_experiment(self, name, algorithm, dataset, metrics):
        if algorithm not in self.schema["Algorithm"]:
            raise ValueError(f"Algorithm '{algorithm}' not found in schema.")
        if dataset not in self.schema["Dataset"]:
            raise ValueError(f"Dataset '{dataset}' not found in schema.")
        self.schema["Experiment"][name] = {
            "algorithm": algorithm,
            "dataset": dataset,
            "metrics": metrics
        }

    def to_json(self):
        return json.dumps(self.schema, indent=4)

def train_model(X, y, num_epochs=100, learning_rate=0.01):
    model = torch.nn.Linear(X.shape[1], 1)
    criterion = torch.nn.MSELoss()
    optimizer = torch.optim.SGD(model.parameters(), lr=learning_rate)

    for epoch in range(num_epochs):
        optimizer.zero_grad()
        outputs = model(X)
        loss = criterion(outputs, y)
        loss.backward()
        optimizer.step()

    return model, loss.item()

if __name__ == '__main__':
    # Create ML-Schema instance
    ml_schema = MLSchema()

    # Add algorithm to schema
    ml_schema.add_algorithm(
        name="LinearRegression",
        description="A simple linear regression model using PyTorch.",
        hyperparameters={"learning_rate": 0.01, "num_epochs": 100}
    )

    # Add dataset to schema
    X = np.random.rand(100, 2).astype(np.float32)
    y = (3 * X[:, 0] + 2 * X[:, 1] + np.random.randn(100) * 0.1).astype(np.float32).reshape(-1, 1)
    ml_schema.add_dataset(
        name="SyntheticDataset",
        description="A synthetic dataset for linear regression.",
        features=X.tolist(),
        labels=y.tolist()
    )

    # Train model
    X_tensor = torch.tensor(X)
    y_tensor = torch.tensor(y)
    model, final_loss = train_model(X_tensor, y_tensor)

    # Add experiment to schema
    ml_schema.add_experiment(
        name="LinearRegressionExperiment",
        algorithm="LinearRegression",
        dataset="SyntheticDataset",
        metrics={"final_loss": final_loss}
    )

    # Print schema as JSON
    print(ml_schema.to_json())