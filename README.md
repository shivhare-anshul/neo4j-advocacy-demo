## Neo4j Advocacy Challenge – Mini Graph Recommendation Demo

This repo is a **small, focused demo** built for the **Neo4j Advocacy Challenge**.  
It shows how to:

- **Model a simple recommendation graph** (users, movies, genres) in Neo4j
- **Write clear Cypher queries** to answer real questions
- **Run the demo end‑to‑end in Python** using the official Neo4j driver

The goal is to be **short, practical, and easy for a developer to copy‑paste and adapt**.

---

## 1. What this demo covers (story in 2–3 minutes)

Imagine you are building a **movie recommendation feature**.
You want to answer questions like:

- *“What movies has this user liked?”*
- *“Which users have similar tastes?”*
- *“What movie should we recommend next?”*

Relational schemas for this get complex very quickly (join tables, multiple JOINs, etc.).  
In Neo4j, we model this directly as a **graph**:

- `(:User)` nodes – people using the product
- `(:Movie)` nodes – movies in the catalog
- `(:Genre)` nodes – categories like `Action`, `Sci-Fi`
- Relationships:
  - `(:User)-[:LIKED]->(:Movie)`
  - `(:Movie)-[:IN_GENRE]->(:Genre)`

Once the graph is in Neo4j, **Cypher** lets us write expressive queries that read like the question itself.

This repo demonstrates:

1. **Creating the graph** (a small, self‑contained dataset)
2. **Running a few core queries**:
   - Movies a user likes
   - Users with similar taste
   - Simple “because you liked X” recommendations

---

## 2. Project structure

```
Neo4j_Assignment/
├── README.md                    # This file - blog-style explanation + instructions
├── ARCHITECTURE.md              # Detailed technical documentation
├── requirements.txt              # Python dependencies (pip)
├── environment.yml               # Conda environment configuration
├── setup_conda_env.sh           # Automated conda environment setup script
└── neo4j_movie_demo.py          # Main demo script with detailed comments
```

**Key Files:**
- `README.md` – Short "blog‑style" explanation + quick start instructions
- `ARCHITECTURE.md` – Detailed technical documentation (architecture, code walkthrough, outputs)
- `requirements.txt` – Python dependencies for pip installation
- `environment.yml` – Conda environment configuration
- `setup_conda_env.sh` – Automated script to create conda environment
- `neo4j_movie_demo.py` – End‑to‑end script with comprehensive docstrings:
  - Connects to Neo4j
  - Creates sample data
  - Runs and prints Cypher query results
  - Fully documented with function inputs/outputs

You can also turn this into a **Jupyter notebook** if you prefer a more interactive demo.

---

## 3. Prerequisites

You need:

- **Python 3.9+** (Python 3.10 recommended)
- **Conda** (Miniconda or Anaconda) - *recommended* OR **pip** for package management
- A running **Neo4j** instance:
  - **Neo4j Aura** (free tier) - *recommended for quick start*: https://neo4j.com/cloud/aura/
  - **Local Neo4j Desktop**: https://neo4j.com/download/
  - **Docker**: `docker run -p 7474:7474 -p 7687:7687 neo4j:latest`
- Connection details (you'll get these from your Neo4j instance):
  - `NEO4J_URI` – e.g. `neo4j+s://<your-aura-id>.databases.neo4j.io` or `bolt://localhost:7687`
  - `NEO4J_USER` – typically `neo4j`
  - `NEO4J_PASSWORD` – your database password

---

## 3.5. Quick Start (Copy-Paste Ready)

**Want to run it immediately?** Follow these steps:

### Step 1: Start Neo4j Docker Container

```bash
docker run -d --name neo4j-demo \
  -p 7474:7474 -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/neo4j123 \
  neo4j:5
```

**Verify it's running:**
```bash
docker ps --filter "name=neo4j-demo"
```

### Step 2: Setup Conda Environment & Run Demo

```bash
cd Neo4j_Assignment
conda env create -f environment.yml
conda activate neo4j-demo
export NEO4J_URI="bolt://localhost:7687"
export NEO4J_USER="neo4j"
export NEO4J_PASSWORD="neo4j123"
python neo4j_movie_demo.py
```

**Expected Output:**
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

**✅ If you see this output, everything is working!**

> **Note:** For detailed testing instructions, troubleshooting, and verification steps, see `HOW_TO_TEST.md`.

---

## 4. Setup and how to run

### Option A: Using Conda (Recommended)

#### Step 1: Create conda environment

**Automated setup (easiest):**
```bash
cd Neo4j_Assignment
./setup_conda_env.sh
```

**Manual setup:**
```bash
cd Neo4j_Assignment
conda env create -f environment.yml
```

#### Step 2: Activate the environment

```bash
conda activate neo4j-demo
```

#### Step 3: Start Neo4j locally with Docker Desktop (no account needed)

Make sure **Docker Desktop** is running on your machine, then in a **new terminal** run:

```bash
docker run -d --name neo4j-demo \
  -p 7474:7474 -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/neo4j123 \
  neo4j:5
```

**Note**: The `-d` flag runs the container in detached mode (background), and `--name neo4j-demo` gives it a friendly name.

This will:
- Start a local Neo4j instance on `bolt://localhost:7687`
- Expose Neo4j Browser at `http://localhost:7474`
- Create a user `neo4j` with password `neo4j123` (minimum 8 characters required)

**Keep this container running** while you run the Python demo.

**To stop the container later:**
```bash
docker stop neo4j-demo
docker rm neo4j-demo
```

**To view Neo4j Browser:**
Open `http://localhost:7474` in your browser and log in with:
- **Username**: `neo4j`
- **Password**: `neo4j123`

#### Step 4: Set Neo4j credentials

Export environment variables:

```bash
export NEO4J_URI="neo4j+s://<your-aura-id>.databases.neo4j.io"
export NEO4J_USER="neo4j"
export NEO4J_PASSWORD="<your-password>"
```

**For local Neo4j via Docker Desktop (command above):**
```bash
export NEO4J_URI="bolt://localhost:7687"
export NEO4J_USER="neo4j"
export NEO4J_PASSWORD="neo4j123"
```

#### Step 5: Run the demo

```bash
python neo4j_movie_demo.py
```

---

### Option B: Using pip

#### Step 1: Install dependencies

```bash
cd Neo4j_Assignment
pip install -r requirements.txt
```

#### Step 2: Set Neo4j credentials

Same as Step 3 in Option A above.

#### Step 3: Run the demo

```bash
python neo4j_movie_demo.py
```

---

### 4.1. Expected Output

When you run the demo successfully, you should see output like this:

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

**What the output means:**
- **Movies liked by Alice**: Shows all movies Alice has liked (direct query)
- **Users with similar taste**: Shows users who liked at least one movie in common with Alice
- **Recommended movies**: Movies liked by similar users that Alice hasn't seen yet (collaborative filtering)

**Where to track output:**
- All output is printed to **stdout** (your terminal/console)
- You can redirect to a file: `python neo4j_movie_demo.py > output.txt`
- For visual graph exploration, use **Neo4j Browser** (http://localhost:7474) or **Neo4j Workspace** (for Aura)

---

### 4.2. Troubleshooting

**Error: "NEO4J_URI, NEO4J_USER, and NEO4J_PASSWORD must be set"**
- Make sure you've exported the environment variables before running the script
- Check: `echo $NEO4J_URI` should show your URI

**Error: "Failed to establish connection"**
- Verify your Neo4j instance is running
- Check your URI format (use `neo4j+s://` for Aura, `bolt://` for local)
- Verify username/password are correct

**Error: "ModuleNotFoundError: No module named 'neo4j'"**
- Make sure you've activated the conda environment: `conda activate neo4j-demo`
- Or install dependencies: `pip install -r requirements.txt`

**No recommendations found:**
- This is normal with the tiny demo dataset
- The algorithm finds movies liked by similar users; if Alice already liked all of them, no recommendations appear
- See `ARCHITECTURE.md` for details on the recommendation algorithm

---

### 4.3. Visualizing the Graph

After running the demo, you can visualize the graph:

1. **Neo4j Browser** (local): Open http://localhost:7474
2. **Neo4j Workspace** (Aura): Log into your Aura console
3. Run this Cypher query to see all demo data:
   ```cypher
   MATCH (n)
   RETURN n
   ```
4. Or see the full graph with relationships:
   ```cypher
   MATCH (n)-[r]->(m)
   RETURN n, r, m
   ```

---

## 5. What the code does (high‑level walkthrough)

In `neo4j_movie_demo.py`:

1. **Connect to Neo4j**
   - Uses the official `neo4j` Python driver
   - Reads `NEO4J_URI`, `NEO4J_USER`, `NEO4J_PASSWORD` from the environment
2. **Create sample data**
   - Creates 3 users: `Alice`, `Bob`, `Carol`
   - Creates a few movies: `The Matrix`, `Inception`, `John Wick`, `Interstellar`
   - Creates genres: `Action`, `Sci-Fi`
   - Links users to movies via `LIKED`
   - Links movies to genres via `IN_GENRE`
3. **Run three key queries**:
   - **Movies liked by Alice**
   - **Users with similar taste to Alice** (overlapping `LIKED` movies)
   - **Movie recommendations for Alice** based on what similar users like
4. **Print results** in a way that is easy to read in a terminal demo.

This is designed to be **small enough** to explain in **under 3 minutes**, but concrete enough that another developer can:

- Copy the code
- Point it at their own Neo4j instance
- Start iterating on a graph‑backed recommendation feature.

---

## 6. How this fits the Neo4j Advocacy Challenge

- **Format**: A **GitHub repo demo** with a **short blog‑style README** (this file).
- **Audience**: A developer who wants to **see a minimal, end‑to‑end example** of using Neo4j for recommendations.
- **Focus**:  
  - Clear **graph data model**  
  - Simple, readable **Cypher queries**  
  - Practical **Python integration** using the official driver.

You can extend this with:

- A Jupyter notebook version
- Additional queries (e.g., shortest paths, top‑N recommendations)
- A short screen‑recorded walkthrough using this exact script and graph.


