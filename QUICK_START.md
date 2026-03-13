# Quick Start Guide

## 🚀 Fastest Way to Run the Demo

### Step 1: Create Conda Environment (Recommended)

```bash
cd Neo4j_Assignment
conda env create -f environment.yml
conda activate neo4j-demo
```

**OR use the automated script:**
```bash
./setup_conda_env.sh
conda activate neo4j-demo
```

### Step 2: Set Neo4j Credentials

```bash
export NEO4J_URI="neo4j+s://<your-aura-id>.databases.neo4j.io"
export NEO4J_USER="neo4j"
export NEO4J_PASSWORD="<your-password>"
```

**For local Neo4j:**
```bash
export NEO4J_URI="bolt://localhost:7687"
export NEO4J_USER="neo4j"
export NEO4J_PASSWORD="<your-password>"
```

### Step 3: Run the Demo

```bash
python neo4j_movie_demo.py
```

## ✅ Expected Output

```
Clearing previous demo data...
Creating demo graph...
Demo graph created successfully!

=== Movies liked by Alice ===
- Inception
- The Matrix

=== Users with similar taste to Alice ===
- Bob
- Carol

=== Recommended movies for Alice ===
- Interstellar
- John Wick

=== Demo completed successfully! ===
Database connection closed.
```

## 📚 Documentation Files

- **README.md** - Blog-style explanation + setup instructions
- **ARCHITECTURE.md** - Detailed technical documentation
- **QUICK_START.md** - This file (quick reference)

## 🔍 Troubleshooting

**"ModuleNotFoundError: No module named 'neo4j'"**
→ Activate conda environment: `conda activate neo4j-demo`

**"NEO4J_URI must be set"**
→ Export environment variables (see Step 2)

**"Failed to establish connection"**
→ Check Neo4j is running and credentials are correct

## 📖 Next Steps

1. Read `README.md` for detailed explanation
2. Read `ARCHITECTURE.md` for technical deep-dive
3. Explore the code in `neo4j_movie_demo.py` (fully documented!)
4. Try modifying queries or adding new features

