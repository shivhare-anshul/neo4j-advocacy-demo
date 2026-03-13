"""
Neo4j Movie Recommendation Demo

This script demonstrates a simple movie recommendation system using Neo4j graph database.
It creates a small graph of users, movies, and genres, then runs queries to:
- Find movies liked by a user
- Find users with similar taste
- Generate movie recommendations based on similar users

Author: Neo4j Advocacy Challenge Submission

Libraries Used:
    - os: Standard library for accessing environment variables (NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD)
    - neo4j.GraphDatabase: Official Neo4j Python driver for connecting to Neo4j database
      Purpose: Provides connection management, session handling, and Cypher query execution
"""

# Standard library import: Used to read environment variables for Neo4j connection credentials
import os

# Neo4j Python driver: Official library for connecting to Neo4j graph database
# GraphDatabase: Main class that provides driver creation and connection management
# Purpose: Enables Python applications to connect to Neo4j, execute Cypher queries, and manage transactions
from neo4j import GraphDatabase


def get_driver():
    """
    Create and return a Neo4j driver instance using environment variables.
    
    This function establishes a connection to the Neo4j database.
    
    Input:
        None (reads from environment variables)
        
    Environment Variables Required:
        NEO4J_URI (str): The connection URI for Neo4j
                         Examples:
                         - Neo4j Aura: "neo4j+s://<your-instance-id>.databases.neo4j.io"
                         - Local Neo4j: "bolt://localhost:7687"
        NEO4J_USER (str): Username for Neo4j authentication (typically "neo4j")
        NEO4J_PASSWORD (str): Password for Neo4j authentication
        
    Output:
        GraphDatabase.driver: A Neo4j driver instance ready to create sessions
        
    Raises:
        RuntimeError: If any of the required environment variables are missing
        
    Example:
        >>> driver = get_driver()
        >>> session = driver.session()
    """
    # Variable: uri - Stores the Neo4j connection URI (e.g., "bolt://localhost:7687" or "neo4j+s://...")
    # Purpose: Specifies the network address and protocol for connecting to Neo4j database
    uri = os.environ.get("NEO4J_URI")
    
    # Variable: user - Stores the Neo4j username (typically "neo4j")
    # Purpose: Authentication credential for Neo4j database access
    user = os.environ.get("NEO4J_USER")
    
    # Variable: password - Stores the Neo4j password
    # Purpose: Authentication credential for Neo4j database access
    password = os.environ.get("NEO4J_PASSWORD")

    # Validation: Check if all required environment variables are set
    # Purpose: Ensure connection credentials are available before attempting to connect
    if not uri or not user or not password:
        raise RuntimeError(
            "NEO4J_URI, NEO4J_USER, and NEO4J_PASSWORD must be set as environment variables."
        )

    # Function: GraphDatabase.driver() - Creates a Neo4j driver instance
    # Purpose: Establishes a connection pool to Neo4j database
    # Parameters:
    #   - uri: Connection string (protocol + address)
    #   - auth: Tuple of (username, password) for authentication
    # Returns: Driver object that can create sessions for executing queries
    return GraphDatabase.driver(uri, auth=(user, password))


def clear_demo_data(tx):
    """
    Remove all demo nodes and relationships from the Neo4j database.
    
    This function deletes only the nodes and relationships created by this demo script
    (identified by labels: DemoUser, DemoMovie, DemoGenre). It does NOT affect
    any other data in your Neo4j database.
    
    Input:
        tx (Transaction): Neo4j transaction object (automatically provided by session.execute_write)
        
    Output:
        None (modifies database state)
        
    Side Effects:
        - Deletes all nodes with label DemoUser and their relationships
        - Deletes all nodes with label DemoMovie and their relationships
        - Deletes all nodes with label DemoGenre and their relationships
        
    Note:
        Uses DETACH DELETE to remove nodes and their relationships in one operation.
        This ensures clean removal even if relationships exist.
        
    Example Usage:
        >>> with driver.session() as session:
        ...     session.execute_write(clear_demo_data)
    """
    # Function: tx.run() - Executes a Cypher query within a transaction
    # Purpose: Sends Cypher query to Neo4j database for execution
    # Note: Neo4j driver requires one Cypher statement per tx.run() call
    
    # Query 1: Delete all DemoUser nodes and their relationships
    # DETACH DELETE: Removes node and all its relationships in one operation
    # Purpose: Clean up user nodes before creating fresh demo data
    tx.run("MATCH (u:DemoUser) DETACH DELETE u")
    
    # Query 2: Delete all DemoMovie nodes and their relationships
    # Purpose: Clean up movie nodes before creating fresh demo data
    tx.run("MATCH (m:DemoMovie) DETACH DELETE m")
    
    # Query 3: Delete all DemoGenre nodes and their relationships
    # Purpose: Clean up genre nodes before creating fresh demo data
    tx.run("MATCH (g:DemoGenre) DETACH DELETE g")


def create_demo_graph(tx):
    """
    Create a small sample graph for the movie recommendation demo.
    
    This function populates the database with:
    - 3 users: Alice, Bob, Carol
    - 4 movies: The Matrix, Inception, John Wick, Interstellar
    - 2 genres: Action, Sci-Fi
    - User-movie relationships (LIKED)
    - Movie-genre relationships (IN_GENRE)
    
    Graph Structure Created:
        (Alice)-[:LIKED]->(The Matrix)
        (Alice)-[:LIKED]->(Inception)
        (Bob)-[:LIKED]->(The Matrix)
        (Bob)-[:LIKED]->(John Wick)
        (Carol)-[:LIKED]->(Inception)
        (Carol)-[:LIKED]->(Interstellar)
        
        (The Matrix)-[:IN_GENRE]->(Action)
        (The Matrix)-[:IN_GENRE]->(Sci-Fi)
        (Inception)-[:IN_GENRE]->(Sci-Fi)
        (John Wick)-[:IN_GENRE]->(Action)
        (Interstellar)-[:IN_GENRE]->(Sci-Fi)
    
    Input:
        tx (Transaction): Neo4j transaction object (automatically provided by session.execute_write)
        
    Output:
        None (modifies database state)
        
    Side Effects:
        Creates nodes and relationships in the Neo4j database
        
    Example Usage:
        >>> with driver.session() as session:
        ...     session.execute_write(create_demo_graph)
    """
    tx.run(
        """
        // Users
        CREATE (alice:DemoUser {name: 'Alice'})
        CREATE (bob:DemoUser {name: 'Bob'})
        CREATE (carol:DemoUser {name: 'Carol'})

        // Movies
        CREATE (matrix:DemoMovie {title: 'The Matrix'})
        CREATE (inception:DemoMovie {title: 'Inception'})
        CREATE (john_wick:DemoMovie {title: 'John Wick'})
        CREATE (interstellar:DemoMovie {title: 'Interstellar'})

        // Genres
        CREATE (action:DemoGenre {name: 'Action'})
        CREATE (scifi:DemoGenre {name: 'Sci-Fi'})

        // Relationships: movies to genres
        CREATE (matrix)-[:IN_GENRE]->(action)
        CREATE (matrix)-[:IN_GENRE]->(scifi)
        CREATE (inception)-[:IN_GENRE]->(scifi)
        CREATE (john_wick)-[:IN_GENRE]->(action)
        CREATE (interstellar)-[:IN_GENRE]->(scifi)

        // Relationships: users to movies
        CREATE (alice)-[:LIKED]->(matrix)
        CREATE (alice)-[:LIKED]->(inception)

        CREATE (bob)-[:LIKED]->(matrix)
        CREATE (bob)-[:LIKED]->(john_wick)

        CREATE (carol)-[:LIKED]->(inception)
        CREATE (carol)-[:LIKED]->(interstellar);
        """
    )


def movies_liked_by_user(tx, user_name: str):
    """
    Query all movies that a specific user has liked.
    
    This function finds all movies connected to a user via the LIKED relationship.
    It's a simple traversal query that demonstrates basic graph pattern matching.
    
    Cypher Query Logic:
        1. Match a DemoUser node with the given name
        2. Follow LIKED relationships to DemoMovie nodes
        3. Return movie titles sorted alphabetically
    
    Input:
        tx (Transaction): Neo4j transaction object (automatically provided by session.execute_read)
        user_name (str): Name of the user to query (e.g., "Alice", "Bob", "Carol")
        
    Output:
        list[str]: A list of movie titles that the user has liked, sorted alphabetically.
                   Returns empty list if user doesn't exist or has no liked movies.
        
    Example:
        >>> with driver.session() as session:
        ...     movies = session.execute_read(movies_liked_by_user, "Alice")
        ...     print(movies)
        ['Inception', 'The Matrix']
        
    Query Pattern:
        (User {name: "Alice"})-[:LIKED]->(Movie)
    """
    # Variable: result - Result object returned by tx.run()
    # Purpose: Contains query results that can be iterated to access records
    # Type: neo4j.Result (iterable collection of records)
    result = tx.run(
        """
        MATCH (u:DemoUser {name: $name})-[:LIKED]->(m:DemoMovie)
        RETURN m.title AS title
        ORDER BY title
        """,
        name=user_name,  # Parameter binding: Safely injects user_name into Cypher query
    )
    
    # List comprehension: Extracts "title" field from each record in result
    # Purpose: Converts Neo4j result records into a Python list of strings
    # Variable: record - Individual result record from Neo4j query
    # record["title"] - Accesses the "title" field from the record
    return [record["title"] for record in result]


def similar_users(tx, user_name: str):
    """
    Find users who have liked at least one movie in common with the target user.
    
    This function identifies users with overlapping movie preferences by finding
    users who have LIKED at least one of the same movies as the target user.
    
    Cypher Query Logic:
        1. Start with the target user
        2. Find movies they've liked
        3. Find other users who have also liked those same movies
        4. Exclude the target user from results
        5. Return distinct user names
    
    Input:
        tx (Transaction): Neo4j transaction object (automatically provided by session.execute_read)
        user_name (str): Name of the target user (e.g., "Alice")
        
    Output:
        list[str]: A list of user names who share at least one liked movie with the target user.
                   Returns empty list if no similar users found.
        
    Example:
        >>> with driver.session() as session:
        ...     similar = session.execute_read(similar_users, "Alice")
        ...     print(similar)
        ['Bob', 'Carol']
        # Bob and Carol both liked at least one movie that Alice also liked
        
    Query Pattern:
        (TargetUser)-[:LIKED]->(Movie)<-[:LIKED]-(SimilarUser)
        WHERE SimilarUser <> TargetUser
    """
    # Variable: result - Query result containing similar user names
    # Purpose: Stores records returned by Cypher query matching users with common movie preferences
    result = tx.run(
        """
        MATCH (u:DemoUser {name: $name})-[:LIKED]->(m:DemoMovie)<-[:LIKED]-(other:DemoUser)
        WHERE other <> u
        RETURN DISTINCT other.name AS name
        ORDER BY name
        """,
        name=user_name,  # Parameter binding: Prevents Cypher injection, safely passes user name
    )
    
    # List comprehension: Extracts user names from query results
    # Purpose: Converts Neo4j records into Python list of user name strings
    return [record["name"] for record in result]


def recommendations_for_user(tx, user_name: str):
    """
    Generate movie recommendations for a user based on similar users' preferences.
    
    This function implements a simple collaborative filtering recommendation algorithm:
    1. Find users who have liked at least one movie in common with the target user
    2. Find movies that those similar users liked
    3. Filter out movies the target user has already liked
    4. Return the remaining movies as recommendations
    
    Recommendation Algorithm:
        - Collaborative Filtering (user-based)
        - Assumption: If users liked similar movies, they might like other movies
                      that similar users enjoyed
    
    Cypher Query Logic:
        1. Start with target user and their liked movies
        2. Find other users who liked those same movies
        3. Find movies those similar users liked
        4. Exclude movies the target user already liked
        5. Return distinct recommendations
    
    Input:
        tx (Transaction): Neo4j transaction object (automatically provided by session.execute_read)
        user_name (str): Name of the user to generate recommendations for (e.g., "Alice")
        
    Output:
        list[str]: A list of movie titles recommended for the user, sorted alphabetically.
                   Returns empty list if no recommendations found (e.g., user already liked
                   all movies that similar users liked, or no similar users exist).
        
    Example:
        >>> with driver.session() as session:
        ...     recs = session.execute_read(recommendations_for_user, "Alice")
        ...     print(recs)
        ['Interstellar', 'John Wick']
        # These are movies liked by Bob/Carol (similar to Alice) that Alice hasn't seen
        
    Query Pattern:
        (TargetUser)-[:LIKED]->(CommonMovie)<-[:LIKED]-(SimilarUser)-[:LIKED]->(Recommendation)
        WHERE SimilarUser <> TargetUser AND NOT (TargetUser)-[:LIKED]->(Recommendation)
        
    Note:
        This is a simplified recommendation algorithm. Production systems would typically:
        - Weight recommendations by similarity scores
        - Consider genre preferences
        - Use more sophisticated algorithms (e.g., PageRank, GDS algorithms)
        - Filter by popularity, recency, etc.
    """
    # Variable: result - Query result containing recommended movie titles
    # Purpose: Stores records from collaborative filtering query that finds movies liked by similar users
    result = tx.run(
        """
        MATCH (u:DemoUser {name: $name})-[:LIKED]->(m:DemoMovie)
        MATCH (m)<-[:LIKED]-(other:DemoUser)-[:LIKED]->(rec:DemoMovie)
        WHERE other <> u
          AND NOT (u)-[:LIKED]->(rec)
        RETURN DISTINCT rec.title AS title
        ORDER BY title
        """,
        name=user_name,  # Parameter binding: Safely injects user name into query
    )
    
    # List comprehension: Extracts movie titles from recommendation query results
    # Purpose: Converts Neo4j result records into Python list of recommended movie title strings
    return [record["title"] for record in result]


def run_demo():
    """
    Main function that orchestrates the entire demo workflow.
    
    This function:
    1. Establishes connection to Neo4j
    2. Clears any existing demo data
    3. Creates fresh demo graph data
    4. Runs three demonstration queries
    5. Prints results to console
    6. Closes the database connection
    
    Workflow:
        Step 1: Connect to Neo4j using environment variables
        Step 2: Clear previous demo data (DemoUser, DemoMovie, DemoGenre nodes)
        Step 3: Create new demo graph (users, movies, genres, relationships)
        Step 4: Query movies liked by Alice
        Step 5: Query users similar to Alice
        Step 6: Generate recommendations for Alice
        Step 7: Print all results to console
        Step 8: Close database connection
    
    Input:
        None (reads Neo4j credentials from environment variables)
        
    Output:
        None (prints results to stdout)
        
    Side Effects:
        - Modifies Neo4j database (clears and creates demo data)
        - Prints to console
        
    Raises:
        RuntimeError: If Neo4j connection environment variables are not set
        Exception: Any Neo4j connection or query errors
        
    Example Output:
        === Movies liked by Alice ===
        - Inception
        - The Matrix
        
        === Users with similar taste to Alice ===
        - Bob
        - Carol
        
        === Recommended movies for Alice ===
        - Interstellar
        - John Wick
        
    Note:
        The target user is hardcoded as "Alice" for this demo. You can modify
        this to accept command-line arguments or make it configurable.
    """
    # Step 1: Establish connection to Neo4j database
    # Variable: driver - Neo4j driver instance that manages connection pool
    # Purpose: Provides connection management and session creation capabilities
    # Function: get_driver() - Creates driver from environment variables
    driver = get_driver()

    try:
        # Step 2: Create a session for executing queries
        # Function: driver.session() - Creates a new database session
        # Purpose: Session provides transaction management and query execution context
        # Context manager (with): Automatically closes session when done, even on errors
        with driver.session() as session:
            # Step 3: Clear any existing demo data to ensure clean state
            # Function: session.execute_write() - Executes write transaction (modifies database)
            # Purpose: Ensures we start with a clean slate, removes old demo data
            # Function: clear_demo_data() - Deletes all demo nodes and relationships
            print("Clearing previous demo data...")
            session.execute_write(clear_demo_data)
            
            # Step 4: Create fresh demo graph with sample data
            # Function: session.execute_write() - Executes write transaction
            # Purpose: Creates new demo graph data (users, movies, genres, relationships)
            # Function: create_demo_graph() - Creates sample graph structure
            print("Creating demo graph...")
            session.execute_write(create_demo_graph)
            print("Demo graph created successfully!\n")

            # Step 5: Set target user for demonstration queries
            # Variable: target_user - String containing the user name to query
            # Purpose: Centralized configuration for which user to demonstrate queries on
            target_user = "Alice"
            
            # Step 6: Query 1 - Find movies liked by the target user
            # Function: session.execute_read() - Executes read-only transaction (queries data)
            # Purpose: Retrieves data without modifying the database
            # Function: movies_liked_by_user() - Queries movies connected via LIKED relationship
            # Variable: liked - List of movie title strings that the user has liked
            print(f"=== Movies liked by {target_user} ===")
            liked = session.execute_read(movies_liked_by_user, target_user)
            if liked:
                # Loop: Iterates through list of liked movie titles
                # Variable: title - Individual movie title string from the list
                for title in liked:
                    print(f"- {title}")
            else:
                print(f"No movies found for {target_user}")
            
            # Step 7: Query 2 - Find users with similar taste
            # Function: session.execute_read() - Read-only transaction
            # Function: similar_users() - Finds users who share at least one liked movie
            # Variable: sims - List of user name strings with similar preferences
            print(f"\n=== Users with similar taste to {target_user} ===")
            sims = session.execute_read(similar_users, target_user)
            if sims:
                # Loop: Iterates through list of similar user names
                # Variable: name - Individual user name string from the list
                for name in sims:
                    print(f"- {name}")
            else:
                print(f"No similar users found for {target_user}")
            
            # Step 8: Query 3 - Generate recommendations
            # Function: session.execute_read() - Read-only transaction
            # Function: recommendations_for_user() - Implements collaborative filtering algorithm
            # Variable: recs - List of recommended movie title strings
            print(f"\n=== Recommended movies for {target_user} ===")
            recs = session.execute_read(recommendations_for_user, target_user)
            if recs:
                # Loop: Iterates through list of recommended movie titles
                # Variable: title - Individual recommended movie title string
                for title in recs:
                    print(f"- {title}")
            else:
                print("No recommendations found (with this tiny demo dataset).")
                print("This might happen if:")
                print("  - The user already liked all movies that similar users liked")
                print("  - No similar users exist")
                print("  - The demo dataset is too small")
            
            print("\n=== Demo completed successfully! ===")
    
    finally:
        # Step 9: Always close the driver connection, even if errors occur
        # Function: driver.close() - Closes all connections in the driver's connection pool
        # Purpose: Ensures proper cleanup of database resources, prevents connection leaks
        # finally block: Guarantees this runs even if exceptions occur in try block
        driver.close()
        print("Database connection closed.")


if __name__ == "__main__":
    run_demo()


