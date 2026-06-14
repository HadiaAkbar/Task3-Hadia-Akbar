# AI Recommendation Logic System

## Project Overview
This project is part of the **DecodeLabs Industrial Training Kit (Project 3)**. The goal is to build a digital engine that understands user intent and matches user profiles with item attributes using pure similarity logic.

## Key Features
- **User Preference Input**: Takes user interests as input.
- **Pattern Alignment**: Uses **Cosine Similarity** to match user interests with item tags.
- **Dynamic Recommendations**: Displays items sorted by their relevance (similarity score).
- **Pure Algorithmic Logic**: Implemented without external machine learning libraries to demonstrate fundamental understanding of recommendation concepts.

## How it Works
1. The system maintains a dataset of items (e.g., movies) with associated tags.
2. It accepts a list of user interests.
3. It calculates a similarity score between the user's interests and each item's tags.
4. It displays the most relevant items to the user.

## Requirements
- Python 3.x

## How to Run
```bash
python3 recommendation_system.py
```

## Developed by
- **Hadia Akbar** (Project Task 3)
- Powered by **DecodeLabs**
