# 🧪 Complete Testing Guide - How to Test Everything

This guide shows you **exactly how to test** the Neo4j demo end-to-end, verify each component, and troubleshoot issues.

---

## ✅ Current Status Check

### **Is Neo4j Running?**

Run this command to check:

```bash
docker ps --filter "name=neo4j-demo"
```

**✅ Expected Output (if running):**
```
CONTAINER ID   NAMES        STATUS             PORTS
c4f06ebe2d3a   neo4j-demo   Up X hours/minutes   0.0.0.0:7474->7474/tcp, 0.0.0.0:7687->7687/tcp
```

**❌ If container is NOT running:**
```
CONTAINER ID   NAMES   STATUS   PORTS
```
(Empty output means container is stopped)

**To start it again:**
```bash
docker start neo4j-demo
```

---

## 🧪 Step-by-Step Testing Guide

### **Test 1: Verify Docker Container Status**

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
# Check all containers (including stopped)
docker ps -a --filter "name=neo4j-demo"

# Start the container
docker start neo4j-demo

# Verify it started
docker ps --filter "name=neo4j-demo"
```

---

### **Test 2: Verify Neo4j is Accessible**

**Test Neo4j Browser (HTTP):**
```bash
curl -s http://localhost:7474 | head -5
```

**✅ Expected Output:**
```json
{"bolt_routing":"neo4j://localhost:7687","query":"http://localhost:7474/db/{databaseName}/query/v2",...}
```

**❌ If it fails:**
- Container might not be running → Run Test 1
- Port might be blocked → Check `docker ps` for port mapping

**Test Bolt Protocol (Python connection):**
```bash
# This will be tested in Test 4 (running the demo)
```

---

### **Test 3: Verify Conda Environment**

**Check if environment exists:**
```bash
conda env list | grep neo4j-demo
```

**✅ Expected Output:**
```
neo4j-demo           * /Users/anshulshivhare/miniforge3/envs/neo4j-demo
```
(The `*` means it's currently active)

**If environment doesn't exist:**
```bash
cd /Users/anshulshivhare/Desktop/Anshul_Github/Neo4j_Assignment
conda env create -f environment.yml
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

**❌ If it fails:**
```bash
conda activate neo4j-demo
pip install neo4j==5.25.0
```

---

### **Test 4: Run the Complete Demo (Main Test)**

**Step 1: Navigate to project directory**
```bash
cd /Users/anshulshivhare/Desktop/Anshul_Github/Neo4j_Assignment
```

**Step 2: Activate conda environment**
```bash
conda activate neo4j-demo
```

**Step 3: Set environment variables**
```bash
export NEO4J_URI="bolt://localhost:7687"
export NEO4J_USER="neo4j"
export NEO4J_PASSWORD="neo4j123"
```

**Step 4: Run the demo**
```bash
python neo4j_movie_demo.py
```

**✅ Expected Output:**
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

**❌ Common Errors & Fixes:**

**Error: "NEO4J_URI, NEO4J_USER, and NEO4J_PASSWORD must be set"**
- **Fix:** Make sure you exported all three environment variables (Step 3)

**Error: "Failed to establish connection"**
- **Fix:** Check if Neo4j container is running: `docker ps --filter "name=neo4j-demo"`
- **Fix:** Verify password is correct: `echo $NEO4J_PASSWORD` (should show `neo4j123`)

**Error: "ModuleNotFoundError: No module named 'neo4j'"**
- **Fix:** Activate conda environment: `conda activate neo4j-demo`
- **Fix:** Install package: `pip install neo4j==5.25.0`

---

### **Test 5: Visual Verification in Neo4j Browser**

**Step 1: Open Neo4j Browser**
- Open your web browser
- Go to: **http://localhost:7474**

**Step 2: Login**
- **Username:** `neo4j`
- **Password:** `neo4j123`
- Click "Connect"

**Step 3: Run a query to see the graph**

After running the demo script, run this query in Neo4j Browser:

```cypher
MATCH (n)
RETURN n
```

**✅ Expected Result:**
- You should see **9 nodes**:
  - 3 users: Alice, Bob, Carol
  - 4 movies: The Matrix, Inception, John Wick, Interstellar
  - 2 genres: Action, Sci-Fi

**Step 4: See relationships**

```cypher
MATCH (n)-[r]->(m)
RETURN n, r, m
```

**✅ Expected Result:**
- You should see **11 relationships**:
  - 6 LIKED relationships (users → movies)
  - 5 IN_GENRE relationships (movies → genres)

**Step 5: Query specific data**

```cypher
MATCH (u:DemoUser {name: 'Alice'})-[:LIKED]->(m:DemoMovie)
RETURN u.name AS user, m.title AS movie
```

**✅ Expected Result:**
```
user   | movie
-------|------------
Alice  | Inception
Alice  | The Matrix
```

---

### **Test 6: Test Individual Functions (Advanced)**

Create a test script to verify each function:

**Create file: `test_functions.py`**
```python
import os
os.environ['NEO4J_URI'] = 'bolt://localhost:7687'
os.environ['NEO4J_USER'] = 'neo4j'
os.environ['NEO4J_PASSWORD'] = 'neo4j123'

from neo4j_movie_demo import (
    get_driver, 
    movies_liked_by_user, 
    similar_users, 
    recommendations_for_user
)

driver = get_driver()
with driver.session() as session:
    # Test 1: Get movies liked by Alice
    movies = session.execute_read(movies_liked_by_user, "Alice")
    print(f"✅ Test 1 - Movies liked by Alice: {movies}")
    assert len(movies) == 2, "Should have 2 movies"
    
    # Test 2: Get similar users
    similar = session.execute_read(similar_users, "Alice")
    print(f"✅ Test 2 - Similar users: {similar}")
    assert len(similar) == 2, "Should have 2 similar users"
    
    # Test 3: Get recommendations
    recs = session.execute_read(recommendations_for_user, "Alice")
    print(f"✅ Test 3 - Recommendations: {recs}")
    assert len(recs) == 2, "Should have 2 recommendations"
    
    print("\n✅ All function tests passed!")

driver.close()
```

**Run the test:**
```bash
conda activate neo4j-demo
python test_functions.py
```

**✅ Expected Output:**
```
✅ Test 1 - Movies liked by Alice: ['Inception', 'The Matrix']
✅ Test 2 - Similar users: ['Bob', 'Carol']
✅ Test 3 - Recommendations: ['Interstellar', 'John Wick']

✅ All function tests passed!
```

---

## 🔄 Quick Status Check Commands

**One-liner to check everything:**
```bash
echo "=== Docker Status ===" && \
docker ps --filter "name=neo4j-demo" --format "{{.Names}}: {{.Status}}" && \
echo "\n=== Conda Environment ===" && \
conda env list | grep neo4j-demo && \
echo "\n=== Neo4j Package ===" && \
/Users/anshulshivhare/miniforge3/envs/neo4j-demo/bin/python -c "import neo4j; print(f'Installed: {neo4j.__version__}')" && \
echo "\n=== Neo4j Browser ===" && \
curl -s http://localhost:7474 > /dev/null && echo "✅ Accessible" || echo "❌ Not accessible"
```

---

## 🐛 Troubleshooting Guide

### **Problem: Container won't start**

**Check logs:**
```bash
docker logs neo4j-demo
```

**Common issues:**
1. **Port already in use:**
   ```bash
   # Find what's using the port
   lsof -i :7474
   lsof -i :7687
   # Stop the conflicting process or use different ports
   ```

2. **Container name conflict:**
   ```bash
   # Remove old container
   docker rm neo4j-demo
   # Start fresh
   docker run -d --name neo4j-demo -p 7474:7474 -p 7687:7687 -e NEO4J_AUTH=neo4j/neo4j123 neo4j:5
   ```

### **Problem: Can't connect from Python**

**Test connection manually:**
```python
from neo4j import GraphDatabase
driver = GraphDatabase.driver("bolt://localhost:7687", auth=("neo4j", "neo4j123"))
driver.verify_connectivity()
print("✅ Connection successful!")
driver.close()
```

**If it fails:**
- Check container is running: `docker ps`
- Check password: Should be `neo4j123` (8+ characters)
- Check URI: Should be `bolt://localhost:7687` (not `neo4j+s://`)

### **Problem: No data in Neo4j Browser**

**After running the demo, data should be there. If not:**

1. **Check if demo ran successfully:**
   - Look for "Demo graph created successfully!" in output

2. **Manually check in Neo4j Browser:**
   ```cypher
   MATCH (n) RETURN count(n) AS node_count
   ```
   Should return `9` nodes

3. **If count is 0, run demo again:**
   ```bash
   python neo4j_movie_demo.py
   ```

---

## 📊 Expected Results Summary

| Test | What It Checks | Expected Result |
|-----|----------------|-----------------|
| Docker Status | Container running | `Up X hours/minutes` |
| Neo4j Browser | HTTP accessible | JSON response |
| Conda Environment | Environment exists | `neo4j-demo` listed |
| Neo4j Package | Python driver installed | Version `5.25.0` |
| Demo Script | End-to-end execution | All 3 queries return results |
| Neo4j Browser Query | Graph data exists | 9 nodes, 11 relationships |

---

## ✅ Verification Checklist

Before considering everything "working", verify:

- [ ] Docker container `neo4j-demo` is running
- [ ] Neo4j Browser accessible at http://localhost:7474
- [ ] Conda environment `neo4j-demo` exists and is activated
- [ ] Neo4j Python package version 5.25.0 is installed
- [ ] Demo script runs without errors
- [ ] Output shows all 3 sections (movies, similar users, recommendations)
- [ ] Neo4j Browser shows 9 nodes after running demo
- [ ] Neo4j Browser shows 11 relationships after running demo

**If all checkboxes are ✅, everything is working perfectly!**

---

## 🎯 Quick Test Command

**Run this single command to test everything:**
```bash
cd /Users/anshulshivhare/Desktop/Anshul_Github/Neo4j_Assignment && \
conda activate neo4j-demo && \
export NEO4J_URI="bolt://localhost:7687" && \
export NEO4J_USER="neo4j" && \
export NEO4J_PASSWORD="neo4j123" && \
python neo4j_movie_demo.py
```

**If you see the expected output, everything is working! ✅**

