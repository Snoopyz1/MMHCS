
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.feature_extractor import extract_features, get_feature_names

files = [
    r"D:\PTIT\MMHCS\52f418cf6a5177d34668b112a0eb6c3621d7f1fbc046caded45d3750513f539d\52f418cf6a5177d34668b112a0eb6c3621d7f1fbc046caded45d3750513f539d.exe",
    r"D:\PTIT\MMHCS\1334569f29339f990ca7a43d323666c6d1b27d7c5d884c287e254aa8b7345daf\1334569f29339f990ca7a43d323666c6d1b27d7c5d884c287e254aa8b7345daf.exe"
]

feature_names = get_feature_names()

for fp in files:
    print(f"\nAnalyzing: {fp}")
    feat_dict = extract_features(Path(fp))
    if feat_dict:
        for i, name in enumerate(feature_names):
            val = feat_dict[f"feature_{i+1}"]
            print(f"  {name:20}: {val:.4f}")
    else:
        print("  Failed to extract features.")
