# Neo4j Movie Recommendation Demo - Architecture & Implementation Guide

This document provides a comprehensive technical overview of the Neo4j movie recommendation demo, including architecture, code walkthrough, algorithm details, and output interpretation.

---

## Table of Contents

1. [System Architecture](#system-architecture)
2. [Data Model](#data-model)
3. [Code Structure](#code-structure)
4. [Function Reference](#function-reference)
5. [Algorithm Details](#algorithm-details)
6. [Output Interpretation](#output-interpretation)
7. [Execution Flow](#execution-flow)
8. [Extension Ideas](#extension-ideas)

---

## System Architecture

### High-Level Overview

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

### Component Responsibilities

1. **Python Application Layer**
   - Manages database connections
   - Orchestrates data creation and queries
   - Formats and displays results

2. **Neo4j Driver**
   - Provides Python API for Neo4j
   - Handles connection pooling
   - Manages transactions

3. **Neo4j Database**
   - Stores graph data (nodes, relationships, properties)
   - Executes Cypher queries
   - Provides graph traversal capabilities

---

## Data Model

### Graph Schema

```
┌─────────────┐         ┌─────────────┐         ┌─────────────┐
│   User      │         │   Movie     │         │   Genre     │
│             │         │             │         │             │
│ - name      │────────▶│ - title     │────────▶│ - name      │
└─────────────┘ LIKED   └─────────────┘ IN_GENRE└─────────────┘
```

### Node Types

#### DemoUser
- **Label**: `DemoUser`
- **Properties**:
  - `name` (string): User's name (e.g., "Alice", "Bob", "Carol")

#### DemoMovie
- **Label**: `DemoMovie`
- **Properties**:
  - `title` (string): Movie title (e.g., "The Matrix", "Inception")

#### DemoGenre
- **Label**: `DemoGenre`
- **Properties**:
  - `name` (string): Genre name (e.g., "Action", "Sci-Fi")

### Relationship Types

#### LIKED
- **Type**: `LIKED`
- **Direction**: `(:DemoUser)-[:LIKED]->(:DemoMovie)`
- **Meaning**: User has liked/watched this movie
- **Cardinality**: Many-to-many (users can like many movies, movies can be liked by many users)

#### IN_GENRE
- **Type**: `IN_GENRE`
- **Direction**: `(:DemoMovie)-[:IN_GENRE]->(:DemoGenre)`
- **Meaning**: Movie belongs to this genre
- **Cardinality**: Many-to-many (movies can have multiple genres, genres contain many movies)

### Sample Data Graph

```
                    ┌──────────────┐
                    │   Action     │
                    └──────────────┘
                           ▲
                           │ IN_GENRE
                           │
        ┌──────────────┐   │   ┌──────────────┐
        │  The Matrix  │───┘   │  John Wick   │
        └──────────────┘        └──────────────┘
              ▲                        ▲
              │ LIKED                  │ LIKED
              │                        │
        ┌─────┴─────┐          ┌───────┴──────┐
        │   Alice   │          │     Bob      │
        └───────────┘          └──────────────┘
              │
              │ LIKED
              │
        ┌─────▼─────┐
        │ Inception │──────────┐
        └───────────┘          │ IN_GENRE
              ▲                │
              │ LIKED          ▼
              │          ┌──────────────┐
        ┌─────┴─────┐    │    Sci-Fi    │
        │   Carol   │    └──────────────┘
        └───────────┘          ▲
              │                │ IN_GENRE
              │ LIKED          │
              │                │
        ┌─────▼────────────┐   │
        │  Interstellar    │───┘
        └──────────────────┘
```

**Data Summary:**
- **3 Users**: Alice, Bob, Carol
- **4 Movies**: The Matrix, Inception, John Wick, Interstellar
- **2 Genres**: Action, Sci-Fi
- **5 LIKED relationships**: Alice→Matrix, Alice→Inception, Bob→Matrix, Bob→John Wick, Carol→Inception, Carol→Interstellar
- **5 IN_GENRE relationships**: Matrix→Action, Matrix→Sci-Fi, Inception→Sci-Fi, John Wick→Action, Interstellar→Sci-Fi

---

## Code Structure

### File: `neo4j_movie_demo.py`

```
neo4j_movie_demo.py
│
├── Module-level docstring
│   └── Overview of the script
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

### Code Organization Principles

1. **Separation of Concerns**
   - Connection management separate from queries
   - Data creation separate from query execution
   - Each function has a single responsibility

2. **Transaction Management**
   - Write operations use `session.execute_write()`
   - Read operations use `session.execute_read()`
   - Transactions automatically managed by Neo4j driver

3. **Error Handling**
   - Environment variable validation
   - Connection error handling (implicit in driver)
   - Clean resource cleanup (driver.close() in finally block)

---

## Function Reference

### `get_driver()`

**Purpose**: Establish connection to Neo4j database

**Input**: None (reads from environment variables)

**Output**: `GraphDatabase.driver` instance

**Environment Variables Required**:
- `NEO4J_URI`: Database connection URI
- `NEO4J_USER`: Username
- `NEO4J_PASSWORD`: Password

**Example**:
```python
driver = get_driver()
# Returns: <neo4j.Driver object>
```

**Error Handling**: Raises `RuntimeError` if environment variables are missing

---

### `clear_demo_data(tx)`

**Purpose**: Remove all demo nodes and relationships

**Input**: 
- `tx` (Transaction): Neo4j transaction object

**Output**: None (modifies database)

**Cypher Query**:
```cypher
MATCH (u:DemoUser)-[r]->() DETACH DELETE u, r;
MATCH (m:DemoMovie)-[r]->() DETACH DELETE m, r;
MATCH (g:DemoGenre)-[r]->() DETACH DELETE g, r;
```

**What it does**:
- Finds all nodes with labels `DemoUser`, `DemoMovie`, `DemoGenre`
- Uses `DETACH DELETE` to remove nodes and their relationships
- Only affects demo data (doesn't touch other data in database)

**Safety**: Only deletes nodes with demo-specific labels

---

### `create_demo_graph(tx)`

**Purpose**: Create sample graph data for demonstration

**Input**: 
- `tx` (Transaction): Neo4j transaction object

**Output**: None (modifies database)

**What it creates**:
- **3 Users**: Alice, Bob, Carol
- **4 Movies**: The Matrix, Inception, John Wick, Interstellar
- **2 Genres**: Action, Sci-Fi
- **6 LIKED relationships**: User→Movie connections
- **5 IN_GENRE relationships**: Movie→Genre connections

**Cypher Pattern**:
```cypher
CREATE (alice:DemoUser {name: 'Alice'})
CREATE (matrix:DemoMovie {title: 'The Matrix'})
CREATE (alice)-[:LIKED]->(matrix)
```

**Graph Structure Created**: See [Sample Data Graph](#sample-data-graph) above

---

### `movies_liked_by_user(tx, user_name)`

**Purpose**: Query all movies that a specific user has liked

**Input**: 
- `tx` (Transaction): Neo4j transaction object
- `user_name` (str): Name of the user (e.g., "Alice")

**Output**: `list[str]`: List of movie titles, sorted alphabetically

**Cypher Query**:
```cypher
MATCH (u:DemoUser {name: $name})-[:LIKED]->(m:DemoMovie)
RETURN m.title AS title
ORDER BY title
```

**Query Explanation**:
1. `MATCH` finds a `DemoUser` node with matching name
2. Follows `LIKED` relationship to `DemoMovie` nodes
3. Returns movie titles
4. Sorts alphabetically

**Example**:
```python
movies = session.execute_read(movies_liked_by_user, "Alice")
# Returns: ['Inception', 'The Matrix']
```

**Time Complexity**: O(1) to O(n) where n = number of movies liked (indexed lookup)

---

### `similar_users(tx, user_name)`

**Purpose**: Find users who share at least one liked movie with the target user

**Input**: 
- `tx` (Transaction): Neo4j transaction object
- `user_name` (str): Name of the target user

**Output**: `list[str]`: List of user names with similar taste

**Cypher Query**:
```cypher
MATCH (u:DemoUser {name: $name})-[:LIKED]->(m:DemoMovie)<-[:LIKED]-(other:DemoUser)
WHERE other <> u
RETURN DISTINCT other.name AS name
ORDER BY name
```

**Query Explanation**:
1. Start with target user
2. Find movies they liked
3. Find other users who also liked those movies (bidirectional pattern)
4. Exclude the target user
5. Return distinct user names

**Pattern Visualization**:
```
(Alice)-[:LIKED]->(The Matrix)<-[:LIKED]-(Bob)
```

**Example**:
```python
similar = session.execute_read(similar_users, "Alice")
# Returns: ['Bob', 'Carol']
# Bob liked The Matrix (same as Alice)
# Carol liked Inception (same as Alice)
```

**Algorithm**: Simple overlap detection (users with at least one common movie)

---

### `recommendations_for_user(tx, user_name)`

**Purpose**: Generate movie recommendations using collaborative filtering

**Input**: 
- `tx` (Transaction): Neo4j transaction object
- `user_name` (str): Name of the target user

**Output**: `list[str]`: List of recommended movie titles

**Cypher Query**:
```cypher
MATCH (u:DemoUser {name: $name})-[:LIKED]->(m:DemoMovie)
MATCH (m)<-[:LIKED]-(other:DemoUser)-[:LIKED]->(rec:DemoMovie)
WHERE other <> u
  AND NOT (u)-[:LIKED]->(rec)
RETURN DISTINCT rec.title AS title
ORDER BY title
```

**Query Explanation**:
1. Find movies the target user liked
2. Find other users who liked those same movies (similar users)
3. Find movies those similar users liked
4. Exclude movies the target user already liked
5. Return distinct recommendations

**Pattern Visualization**:
```
(Alice)-[:LIKED]->(The Matrix)<-[:LIKED]-(Bob)-[:LIKED]->(John Wick)
WHERE NOT (Alice)-[:LIKED]->(John Wick)
```

**Example**:
```python
recs = session.execute_read(recommendations_for_user, "Alice")
# Returns: ['Interstellar', 'John Wick']
# Interstellar: Liked by Carol (similar to Alice via Inception)
# John Wick: Liked by Bob (similar to Alice via The Matrix)
```

**Algorithm**: User-based collaborative filtering

---

### `run_demo()`

**Purpose**: Main orchestration function that runs the complete demo

**Input**: None (reads Neo4j credentials from environment)

**Output**: None (prints to stdout)

**Execution Flow**:
1. Create driver connection
2. Create session
3. Clear previous demo data
4. Create fresh demo graph
5. Query movies liked by Alice
6. Query similar users
7. Generate recommendations
8. Print all results
9. Close connection

**Error Handling**: Uses try/finally to ensure driver is always closed

**Console Output**: See [Output Interpretation](#output-interpretation) below

---

## Algorithm Details

### Recommendation Algorithm: User-Based Collaborative Filtering

**Type**: Collaborative Filtering (User-Based)

**Principle**: Users who liked similar items in the past will like similar items in the future.

**Steps**:
1. **Find Similar Users**: Identify users who have liked at least one movie in common with the target user
2. **Collect Preferences**: Gather movies liked by similar users
3. **Filter Already Liked**: Remove movies the target user has already liked
4. **Return Recommendations**: Return remaining movies as recommendations

**Strengths**:
- Simple to understand and implement
- Works well with sparse data
- No need for item features (genres, etc.)

**Limitations**:
- Doesn't consider similarity strength (all similar users weighted equally)
- Doesn't use genre information
- No popularity or recency weighting
- Can be slow with large user bases

**Improvements for Production**:
1. **Similarity Scoring**: Use Jaccard similarity or cosine similarity
2. **Weighted Recommendations**: Weight by similarity score
3. **Hybrid Approach**: Combine with content-based filtering (genres)
4. **Graph Data Science**: Use Neo4j GDS algorithms (PageRank, node similarity)
5. **Popularity Filtering**: Boost popular movies
6. **Diversity**: Ensure recommendations span multiple genres

### Example: How Recommendations Are Generated

**For Alice**:
1. Alice liked: [The Matrix, Inception]
2. Similar users:
   - Bob (liked The Matrix) → Bob also liked: [John Wick]
   - Carol (liked Inception) → Carol also liked: [Interstellar]
3. Recommendations: [John Wick, Interstellar] (movies Alice hasn't liked)

**For Bob**:
1. Bob liked: [The Matrix, John Wick]
2. Similar users:
   - Alice (liked The Matrix) → Alice also liked: [Inception]
3. Recommendations: [Inception] (Bob hasn't liked it)

---

## Output Interpretation

### Expected Console Output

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

### Output Breakdown

#### Section 1: "Movies liked by Alice"
**What it shows**: Direct query result - all movies Alice has liked

**How to interpret**:
- This is a simple traversal query
- Shows the direct `LIKED` relationships from Alice
- Sorted alphabetically for readability

**Expected values**: 
- `['Inception', 'The Matrix']` (Alice's liked movies)

---

#### Section 2: "Users with similar taste to Alice"
**What it shows**: Users who share at least one movie preference with Alice

**How to interpret**:
- **Bob**: Liked "The Matrix" (same as Alice) → Similar
- **Carol**: Liked "Inception" (same as Alice) → Similar
- Users are considered similar if they liked at least one common movie

**Expected values**: 
- `['Bob', 'Carol']` (both share at least one movie with Alice)

**Algorithm**: Overlap detection (set intersection)

---

#### Section 3: "Recommended movies for Alice"
**What it shows**: Movies that similar users liked, but Alice hasn't seen yet

**How to interpret**:
- **Interstellar**: Liked by Carol (similar to Alice via Inception)
- **John Wick**: Liked by Bob (similar to Alice via The Matrix)
- These are recommendations based on collaborative filtering

**Expected values**: 
- `['Interstellar', 'John Wick']` (movies liked by similar users)

**Algorithm**: User-based collaborative filtering

**Why these recommendations?**:
- Alice and Bob both liked "The Matrix"
- Bob also liked "John Wick" → Recommend to Alice
- Alice and Carol both liked "Inception"
- Carol also liked "Interstellar" → Recommend to Alice

---

### Edge Cases and Special Outputs

#### No Recommendations Found
```
=== Recommended movies for Alice ===
No recommendations found (with this tiny demo dataset).
```

**Possible reasons**:
1. User already liked all movies that similar users liked
2. No similar users exist
3. Demo dataset is too small

**In our demo**: This shouldn't happen with the provided data, but could occur if you modify the graph.

---

#### No Similar Users Found
```
=== Users with similar taste to Alice ===
No similar users found for Alice
```

**Possible reasons**:
1. User is the only one in the database
2. User's movie preferences don't overlap with anyone else

**In our demo**: This shouldn't happen with the provided data.

---

### Where to Track Output

1. **Console/Stdout**: Default output location
   - Run: `python neo4j_movie_demo.py`
   - Output appears in terminal

2. **File Redirect**: Save output to file
   ```bash
   python neo4j_movie_demo.py > output.txt
   ```

3. **Neo4j Browser**: Visual graph exploration
   - Local: http://localhost:7474
   - Aura: Log into Aura console → Open Workspace
   - Run: `MATCH (n) RETURN n` to see all nodes

4. **Neo4j Workspace**: Advanced visualization
   - Better graph visualization
   - Query editor with syntax highlighting
   - Result tables and graphs

---

## Execution Flow

### Complete Execution Sequence

```
1. Script Start
   │
   ├─► Import modules (os, neo4j)
   │
2. run_demo() called
   │
   ├─► get_driver()
   │   ├─► Read NEO4J_URI from environment
   │   ├─► Read NEO4J_USER from environment
   │   ├─► Read NEO4J_PASSWORD from environment
   │   └─► Create GraphDatabase.driver instance
   │
3. Create Session
   │   └─► driver.session()
   │
4. Clear Demo Data (Write Transaction)
   │   └─► clear_demo_data(tx)
   │       └─► Execute Cypher DELETE queries
   │
5. Create Demo Graph (Write Transaction)
   │   └─► create_demo_graph(tx)
   │       └─► Execute Cypher CREATE queries
   │
6. Query 1: Movies Liked (Read Transaction)
   │   └─► movies_liked_by_user(tx, "Alice")
   │       ├─► Execute Cypher MATCH query
   │       └─► Return list of movie titles
   │
7. Print Query 1 Results
   │   └─► Print to console
   │
8. Query 2: Similar Users (Read Transaction)
   │   └─► similar_users(tx, "Alice")
   │       ├─► Execute Cypher MATCH query
   │       └─► Return list of user names
   │
9. Print Query 2 Results
   │   └─► Print to console
   │
10. Query 3: Recommendations (Read Transaction)
    │   └─► recommendations_for_user(tx, "Alice")
    │       ├─► Execute Cypher MATCH query
    │       └─► Return list of movie titles
    │
11. Print Query 3 Results
    │   └─► Print to console
    │
12. Close Session
    │   └─► Session context manager exits
    │
13. Close Driver
    │   └─► driver.close()
    │
14. Script End
```

### Transaction Flow

```
Write Transactions (Modify Data):
┌─────────────────────────────────┐
│ session.execute_write()         │
│   ├─► clear_demo_data(tx)      │
│   └─► create_demo_graph(tx)   │
└─────────────────────────────────┘

Read Transactions (Query Data):
┌─────────────────────────────────┐
│ session.execute_read()          │
│   ├─► movies_liked_by_user()   │
│   ├─► similar_users()          │
│   └─► recommendations_for_user()│
└─────────────────────────────────┘
```

---

## Extension Ideas

### 1. Enhanced Recommendation Algorithm

**Add Similarity Scoring**:
```python
def similarity_score(tx, user1: str, user2: str):
    """Calculate Jaccard similarity between two users."""
    # Find common movies / total unique movies
    # Return score between 0 and 1
```

**Weighted Recommendations**:
```python
def weighted_recommendations(tx, user_name: str):
    """Generate recommendations weighted by user similarity."""
    # Similar users with higher similarity → stronger recommendations
```

### 2. Genre-Based Filtering

**Add Genre Preferences**:
```python
def genre_based_recommendations(tx, user_name: str):
    """Recommend movies based on user's preferred genres."""
    # Find genres of movies user liked
    # Recommend movies in those genres
```

### 3. Neo4j Graph Data Science (GDS)

**Use GDS Algorithms**:
```python
# Node Similarity
# PageRank for popularity
# Community Detection for user clusters
```

### 4. REST API

**Create Flask/FastAPI wrapper**:
```python
@app.get("/recommendations/{user_name}")
def get_recommendations(user_name: str):
    # Return JSON instead of printing
```

### 5. Jupyter Notebook Version

**Interactive exploration**:
- Visualize graph with matplotlib/networkx
- Interactive queries
- Step-by-step explanation

### 6. Additional Queries

**Find shortest path**:
```cypher
MATCH path = shortestPath(
  (u1:DemoUser {name: 'Alice'})-[*]-(u2:DemoUser {name: 'Bob'})
)
RETURN path
```

**Most popular movies**:
```cypher
MATCH (m:DemoMovie)<-[:LIKED]-(u:DemoUser)
RETURN m.title, count(u) AS likes
ORDER BY likes DESC
```

**Genre recommendations**:
```cypher
MATCH (u:DemoUser {name: 'Alice'})-[:LIKED]->(m:DemoMovie)-[:IN_GENRE]->(g:DemoGenre)
MATCH (g)<-[:IN_GENRE]-(rec:DemoMovie)
WHERE NOT (u)-[:LIKED]->(rec)
RETURN DISTINCT rec.title
```

---

## Conclusion

This demo provides a **minimal but complete** example of using Neo4j for recommendations. It demonstrates:

1. ✅ **Graph modeling** - How to structure data as a graph
2. ✅ **Cypher queries** - How to express graph patterns
3. ✅ **Python integration** - How to use Neo4j from Python
4. ✅ **Collaborative filtering** - A real recommendation algorithm

The code is **well-documented**, **easy to understand**, and **ready to extend** for more sophisticated use cases.

For questions or improvements, see the main `README.md` or explore Neo4j's extensive documentation at https://neo4j.com/docs/.

