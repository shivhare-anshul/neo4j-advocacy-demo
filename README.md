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

- *"What movies has this user liked?"*
- *"Which users have similar tastes?"*
- *"What movie should we recommend next?"*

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
   - Simple "because you liked X" recommendations

---

## 2. Project structure

```
Neo4j_Assignment/
├── README.md                    # This file - comprehensive documentation
├── requirements.txt              # Python dependencies (pip)
├── environment.yml               # Conda environment configuration
├── setup_conda_env.sh           # Automated conda environment setup script
└── neo4j_movie_demo.py          # Main demo script with detailed comments
```

**Key Files:**
- `README.md` – Complete documentation (setup, architecture, testing, troubleshooting)
- `requirements.txt` – Python dependencies for pip installation
- `environment.yml` – Conda environment configuration
- `setup_conda_env.sh` – Automated script to create conda environment
- `neo4j_movie_demo.py` – End‑to‑end script with comprehensive docstrings and inline comments

---

## 3. Prerequisites

You need:

- **Python 3.9+** (Python 3.10 recommended)
- **Conda** (Miniconda or Anaconda) - *recommended* OR **pip** for package management
- **Docker Desktop** (for local Neo4j) - *recommended* OR Neo4j Aura account
- Connection details (you'll get these from your Neo4j instance):
  - `NEO4J_URI` – e.g. `bolt://localhost:7687` (local) or `neo4j+s://<your-aura-id>.databases.neo4j.io` (Aura)
  - `NEO4J_USER` – typically `neo4j`
  - `NEO4J_PASSWORD` – your database password (minimum 8 characters)

---

## 4. Quick Start (Copy-Paste Ready)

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

---

## 5. Setup and how to run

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

Same as Step 4 in Option A above.

#### Step 3: Run the demo

```bash
python neo4j_movie_demo.py
```

---

## 6. Expected Output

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

## 7. Testing Guide

### Test 1: Verify Docker Container Status

**Command:**
```bash
docker ps --filter "name=neo4j-demo"
```

**What to look for:**
- ✅ Container name: `neo4j-demo`
- ✅ Status: `Up X hours/minutes` (not "Exited")
- ✅ Ports: Both `7474` and `7687` should be listed

**If container is stopped:**
```bash
docker ps -a --filter "name=neo4j-demo"
docker start neo4j-demo
docker ps --filter "name=neo4j-demo"
```

### Test 2: Verify Neo4j is Accessible

**Test Neo4j Browser (HTTP):**
```bash
curl -s http://localhost:7474 | head -5
```

**✅ Expected Output:**
```json
{"bolt_routing":"neo4j://localhost:7687","query":"http://localhost:7474/db/{databaseName}/query/v2",...}
```

### Test 3: Verify Conda Environment

**Check if environment exists:**
```bash
conda env list | grep neo4j-demo
```

**Verify Neo4j package is installed:**
```bash
conda activate neo4j-demo
python -c "import neo4j; print(f'Neo4j version: {neo4j.__version__}')"
```

**✅ Expected Output:**
```
Neo4j version: 5.25.0
```

### Test 4: Run the Complete Demo

```bash
cd Neo4j_Assignment
conda activate neo4j-demo
export NEO4J_URI="bolt://localhost:7687"
export NEO4J_USER="neo4j"
export NEO4J_PASSWORD="neo4j123"
python neo4j_movie_demo.py
```

### Test 5: Visual Verification in Neo4j Browser

1. Open **http://localhost:7474** in your browser
2. Login with username `neo4j` and password `neo4j123`
3. Run this query to see all demo data:
   ```cypher
   MATCH (n)
   RETURN n
   ```
4. You should see **9 nodes** (3 users, 4 movies, 2 genres)
5. Run this to see relationships:
   ```cypher
   MATCH (n)-[r]->(m)
   RETURN n, r, m
   ```
6. You should see **11 relationships** (6 LIKED, 5 IN_GENRE)

---

## 8. Troubleshooting

**Error: "NEO4J_URI, NEO4J_USER, and NEO4J_PASSWORD must be set"**
- Make sure you've exported the environment variables before running the script
- Check: `echo $NEO4J_URI` should show your URI

**Error: "Failed to establish connection"**
- Verify your Neo4j instance is running: `docker ps --filter "name=neo4j-demo"`
- Check your URI format (use `neo4j+s://` for Aura, `bolt://` for local)
- Verify username/password are correct

**Error: "ModuleNotFoundError: No module named 'neo4j'"**
- Make sure you've activated the conda environment: `conda activate neo4j-demo`
- Or install dependencies: `pip install -r requirements.txt`

**Error: "Invalid value for password. The minimum password length is 8 characters"**
- Use a password with at least 8 characters (e.g., `neo4j123`)

**Container won't start:**
```bash
docker logs neo4j-demo
# Check for port conflicts: lsof -i :7474 or lsof -i :7687
```

**No recommendations found:**
- This is normal with the tiny demo dataset
- The algorithm finds movies liked by similar users; if Alice already liked all of them, no recommendations appear

---

## 9. Architecture & Implementation

### System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Python Application                        │
│  ┌──────────────────────────────────────────────────────┐   │
│  │         neo4j_movie_demo.py                          │   │
│  │  - Connection Management                            │   │
│  │  - Data Creation                                    │   │
│  │  - Query Execution                                 │   │
│  │  - Result Processing                               │   │
│  └──────────────────────────────────────────────────────┘   │
└───────────────────────┬─────────────────────────────────────┘
                        │
                        │ Neo4j Driver (Python SDK)
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│                    Neo4j Database                           │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Graph Storage                                      │   │
│  │  - Nodes (Users, Movies, Genres)                   │   │
│  │  - Relationships (LIKED, IN_GENRE)                 │   │
│  │  - Properties (name, title)                        │   │
│  └──────────────────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Cypher Query Engine                                │   │
│  │  - Pattern Matching                                 │   │
│  │  - Graph Traversal                                 │   │
│  │  - Result Aggregation                              │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

### Data Model

#### Graph Schema

```
┌─────────────┐         ┌─────────────┐         ┌─────────────┐
│   User      │         │   Movie     │         │   Genre     │
│             │         │             │         │             │
│ - name      │────────▶│ - title     │────────▶│ - name      │
└─────────────┘ LIKED   └─────────────┘ IN_GENRE└─────────────┘
```

#### Node Types

- **DemoUser**: Users with `name` property (e.g., "Alice", "Bob", "Carol")
- **DemoMovie**: Movies with `title` property (e.g., "The Matrix", "Inception")
- **DemoGenre**: Genres with `name` property (e.g., "Action", "Sci-Fi")

#### Relationship Types

- **LIKED**: `(:DemoUser)-[:LIKED]->(:DemoMovie)` - User has liked this movie
- **IN_GENRE**: `(:DemoMovie)-[:IN_GENRE]->(:DemoGenre)` - Movie belongs to this genre

### Code Structure

```
neo4j_movie_demo.py
│
├── Module-level docstring
│   └── Overview and library purposes
│
├── Imports
│   ├── os (for environment variables)
│   └── neo4j.GraphDatabase (Neo4j driver)
│
├── get_driver()
│   └── Creates Neo4j driver connection
│
├── clear_demo_data(tx)
│   └── Removes demo nodes and relationships
│
├── create_demo_graph(tx)
│   └── Creates sample graph data
│
├── movies_liked_by_user(tx, user_name)
│   └── Query: Find movies liked by a user
│
├── similar_users(tx, user_name)
│   └── Query: Find users with similar taste
│
├── recommendations_for_user(tx, user_name)
│   └── Query: Generate movie recommendations
│
└── run_demo()
    └── Main orchestration function
```

### Function Reference

#### `get_driver()`
- **Purpose**: Establish connection to Neo4j database
- **Input**: None (reads from environment variables)
- **Output**: `GraphDatabase.driver` instance
- **Libraries Used**: `os` (environment variables), `neo4j.GraphDatabase` (driver creation)

#### `clear_demo_data(tx)`
- **Purpose**: Remove all demo nodes and relationships
- **Input**: `tx` (Transaction object)
- **Output**: None (modifies database)
- **Function Used**: `tx.run()` - Executes Cypher DELETE queries

#### `create_demo_graph(tx)`
- **Purpose**: Create sample graph data
- **Input**: `tx` (Transaction object)
- **Output**: None (modifies database)
- **Function Used**: `tx.run()` - Executes Cypher CREATE queries

#### `movies_liked_by_user(tx, user_name)`
- **Purpose**: Query all movies that a specific user has liked
- **Input**: `tx` (Transaction), `user_name` (str)
- **Output**: `list[str]` - List of movie titles
- **Cypher Pattern**: `(User {name: "Alice"})-[:LIKED]->(Movie)`

#### `similar_users(tx, user_name)`
- **Purpose**: Find users who share at least one liked movie
- **Input**: `tx` (Transaction), `user_name` (str)
- **Output**: `list[str]` - List of user names
- **Cypher Pattern**: `(TargetUser)-[:LIKED]->(Movie)<-[:LIKED]-(SimilarUser)`

#### `recommendations_for_user(tx, user_name)`
- **Purpose**: Generate movie recommendations using collaborative filtering
- **Input**: `tx` (Transaction), `user_name` (str)
- **Output**: `list[str]` - List of recommended movie titles
- **Algorithm**: User-based collaborative filtering
- **Cypher Pattern**: `(TargetUser)-[:LIKED]->(CommonMovie)<-[:LIKED]-(SimilarUser)-[:LIKED]->(Recommendation)`

#### `run_demo()`
- **Purpose**: Main orchestration function
- **Input**: None (reads from environment)
- **Output**: None (prints to stdout)
- **Functions Used**: 
  - `get_driver()` - Connection management
  - `driver.session()` - Session creation
  - `session.execute_write()` - Write transactions
  - `session.execute_read()` - Read transactions
  - `driver.close()` - Resource cleanup

### Algorithm Details

#### Recommendation Algorithm: User-Based Collaborative Filtering

**Type**: Collaborative Filtering (User-Based)

**Principle**: Users who liked similar items in the past will like similar items in the future.

**Steps**:
1. **Find Similar Users**: Identify users who have liked at least one movie in common with the target user
2. **Collect Preferences**: Gather movies liked by similar users
3. **Filter Already Liked**: Remove movies the target user has already liked
4. **Return Recommendations**: Return remaining movies as recommendations

**Example:**
- Alice liked: [The Matrix, Inception]
- Similar users:
  - Bob (liked The Matrix) → Bob also liked: [John Wick]
  - Carol (liked Inception) → Carol also liked: [Interstellar]
- Recommendations: [John Wick, Interstellar] (movies Alice hasn't liked)

**Strengths**:
- Simple to understand and implement
- Works well with sparse data
- No need for item features (genres, etc.)

**Limitations**:
- Doesn't consider similarity strength (all similar users weighted equally)
- Doesn't use genre information
- No popularity or recency weighting

### Execution Flow

```
1. Script Start → Import modules (os, neo4j)
2. run_demo() called
3. get_driver() → Read environment variables → Create driver
4. driver.session() → Create session
5. session.execute_write(clear_demo_data) → Delete old data
6. session.execute_write(create_demo_graph) → Create new data
7. session.execute_read(movies_liked_by_user) → Query 1
8. session.execute_read(similar_users) → Query 2
9. session.execute_read(recommendations_for_user) → Query 3
10. Print results
11. driver.close() → Close connection
```

---

## 10. Visualizing the Graph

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

## 11. How this fits the Neo4j Advocacy Challenge

- **Format**: A **GitHub repo demo** with a **comprehensive README** (this file).
- **Audience**: A developer who wants to **see a minimal, end‑to‑end example** of using Neo4j for recommendations.
- **Focus**:  
  - Clear **graph data model**  
  - Simple, readable **Cypher queries**  
  - Practical **Python integration** using the official driver
  - Comprehensive **documentation** with architecture, testing, and troubleshooting

You can extend this with:

- A Jupyter notebook version
- Additional queries (e.g., shortest paths, top‑N recommendations)
- Enhanced recommendation algorithms (similarity scoring, GDS algorithms)
- A REST API wrapper
- A short screen‑recorded walkthrough

---

## 12. Libraries and Technologies Used

### Python Libraries

- **`os`** (Standard Library)
  - **Purpose**: Access environment variables for Neo4j connection credentials
  - **Usage**: `os.environ.get()` to read `NEO4J_URI`, `NEO4J_USER`, `NEO4J_PASSWORD`

- **`neo4j`** (v5.25.0)
  - **Purpose**: Official Neo4j Python driver for database connectivity
  - **Key Components**:
    - `GraphDatabase.driver()` - Creates connection pool to Neo4j
    - `driver.session()` - Creates database session for query execution
    - `session.execute_write()` - Executes write transactions (CREATE, DELETE)
    - `session.execute_read()` - Executes read transactions (MATCH, RETURN)
  - **Why**: Provides secure, efficient connection management and Cypher query execution

### Technologies

- **Neo4j Database** (v5.x)
  - **Purpose**: Graph database for storing nodes, relationships, and properties
  - **Features Used**: Cypher query language, graph traversal, pattern matching

- **Docker**
  - **Purpose**: Containerization for easy Neo4j deployment
  - **Image**: `neo4j:5` (official Neo4j Docker image)

- **Conda**
  - **Purpose**: Python environment and dependency management
  - **Alternative**: pip (also supported)

---

## Conclusion

This demo provides a **minimal but complete** example of using Neo4j for recommendations. It demonstrates:

1. ✅ **Graph modeling** - How to structure data as a graph
2. ✅ **Cypher queries** - How to express graph patterns
3. ✅ **Python integration** - How to use Neo4j from Python
4. ✅ **Collaborative filtering** - A real recommendation algorithm
5. ✅ **Comprehensive documentation** - Architecture, testing, troubleshooting

The code is **well-documented**, **easy to understand**, and **ready to extend** for more sophisticated use cases.

For questions or improvements, explore Neo4j's extensive documentation at https://neo4j.com/docs/.
