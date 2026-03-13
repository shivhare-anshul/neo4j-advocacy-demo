"""
Neo4j Movie Recommendation Demo

This script demonstrates a simple movie recommendation system using Neo4j graph database.
It creates a small graph of users, movies, and genres, then runs queries to:
- Find movies liked by a user
- Find users with similar taste
- Generate movie recommendations based on similar users

Author: Neo4j Advocacy Challenge Submission
"""

import os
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
    uri = os.environ.get("NEO4J_URI")
    user = os.environ.get("NEO4J_USER")
    password = os.environ.get("NEO4J_PASSWORD")

    if not uri or not user or not password:
        raise RuntimeError(
            "NEO4J_URI, NEO4J_USER, and NEO4J_PASSWORD must be set as environment variables."
        )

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
    # Delete all demo nodes and their relationships
    # Using separate queries as Neo4j driver requires one statement per query
    tx.run("MATCH (u:DemoUser) DETACH DELETE u")
    tx.run("MATCH (m:DemoMovie) DETACH DELETE m")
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
    result = tx.run(
        """
        MATCH (u:DemoUser {name: $name})-[:LIKED]->(m:DemoMovie)
        RETURN m.title AS title
        ORDER BY title
        """,
        name=user_name,
    )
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
    result = tx.run(
        """
        MATCH (u:DemoUser {name: $name})-[:LIKED]->(m:DemoMovie)<-[:LIKED]-(other:DemoUser)
        WHERE other <> u
        RETURN DISTINCT other.name AS name
        ORDER BY name
        """,
        name=user_name,
    )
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
    result = tx.run(
        """
        MATCH (u:DemoUser {name: $name})-[:LIKED]->(m:DemoMovie)
        MATCH (m)<-[:LIKED]-(other:DemoUser)-[:LIKED]->(rec:DemoMovie)
        WHERE other <> u
          AND NOT (u)-[:LIKED]->(rec)
        RETURN DISTINCT rec.title AS title
        ORDER BY title
        """,
        name=user_name,
    )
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
    driver = get_driver()

    try:
        # Step 2: Create a session for executing queries
        with driver.session() as session:
            # Step 3: Clear any existing demo data to ensure clean state
            print("Clearing previous demo data...")
            session.execute_write(clear_demo_data)
            
            # Step 4: Create fresh demo graph with sample data
            print("Creating demo graph...")
            session.execute_write(create_demo_graph)
            print("Demo graph created successfully!\n")

            # Step 5: Set target user for demonstration queries
            target_user = "Alice"
            
            # Step 6: Query 1 - Find movies liked by the target user
            print(f"=== Movies liked by {target_user} ===")
            liked = session.execute_read(movies_liked_by_user, target_user)
            if liked:
                for title in liked:
                    print(f"- {title}")
            else:
                print(f"No movies found for {target_user}")
            
            # Step 7: Query 2 - Find users with similar taste
            print(f"\n=== Users with similar taste to {target_user} ===")
            sims = session.execute_read(similar_users, target_user)
            if sims:
                for name in sims:
                    print(f"- {name}")
            else:
                print(f"No similar users found for {target_user}")
            
            # Step 8: Query 3 - Generate recommendations
            print(f"\n=== Recommended movies for {target_user} ===")
            recs = session.execute_read(recommendations_for_user, target_user)
            if recs:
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
        driver.close()
        print("Database connection closed.")


if __name__ == "__main__":
    run_demo()


