import torch
from torch.utils.data import Dataset, DataLoader

class TransactionDataset(Dataset):
    def __init__(self, features, targets):
        if len(features) != len(targets):
            raise ValueError(
                "Features and targets must have the same length"
            )

        self.features = features
        self.targets = targets

    def __len__(self):
        return len(self.features)
    
    def __getitem__(self, index):
        return torch.tensor(self.features[index], dtype=torch.float32), torch.tensor(self.targets[index], dtype=torch.long)

features = [
    [500, 2, 0],
    [1200, 8, 1],
    [300, 1, 0]
]

targets = [0, 1, 0]

dataset = TransactionDataset(features, targets)

dataloader = DataLoader(dataset, batch_size=2, shuffle=False)

for batch_features, batch_targets in dataloader:
    print("Batch Features:", batch_features)
    print("Batch Targets:", batch_targets)
    print()
    print("Features Shape:", batch_features.shape)
    print("Targets Shape:", batch_targets.shape)
    print("--------------------")