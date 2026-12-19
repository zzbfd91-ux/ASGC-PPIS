import torch
import torch.nn as nn
import torch.nn.functional as F


class ProtT5Branch(nn.Module):
    def __init__(self,
                 input_dim=1024,
                 hidden_dim=128,
                 output_dim=62,
                 dropout=0.5):

        super(ProtT5Branch, self).__init__()

        self.norm = nn.LayerNorm(input_dim)

        self.proj = nn.Sequential(
            nn.Linear(input_dim, hidden_dim),
            nn.ReLU(),
            nn.Dropout(dropout),

            nn.Linear(hidden_dim, output_dim)
        )

    def forward(self, x):

        # x: [L, 1024]

        x = self.norm(x)

        x = self.proj(x)

        return x