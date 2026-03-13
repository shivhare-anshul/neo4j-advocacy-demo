#!/bin/bash

# Neo4j Demo - Conda Environment Setup Script
# This script creates a conda environment and installs all required dependencies

set -e  # Exit on any error

echo "=========================================="
echo "Neo4j Demo - Conda Environment Setup"
echo "=========================================="
echo ""

# Check if conda is installed
if ! command -v conda &> /dev/null; then
    echo "ERROR: conda is not installed or not in PATH"
    echo "Please install Miniconda or Anaconda first:"
    echo "  https://docs.conda.io/en/latest/miniconda.html"
    exit 1
fi

echo "✓ Conda found: $(conda --version)"
echo ""

# Environment name
ENV_NAME="neo4j-demo"

# Check if environment already exists
if conda env list | grep -q "^${ENV_NAME} "; then
    echo "⚠️  Environment '${ENV_NAME}' already exists!"
    read -p "Do you want to remove it and create a fresh one? (y/n): " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "Removing existing environment..."
        conda env remove -n ${ENV_NAME} -y
    else
        echo "Keeping existing environment. Activating it..."
        echo ""
        echo "To activate the environment, run:"
        echo "  conda activate ${ENV_NAME}"
        exit 0
    fi
fi

# Create environment from environment.yml
echo "Creating conda environment '${ENV_NAME}'..."
conda env create -f environment.yml

echo ""
echo "=========================================="
echo "✓ Environment created successfully!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Activate the environment:"
echo "   conda activate ${ENV_NAME}"
echo ""
echo "2. Set your Neo4j credentials:"
echo "   export NEO4J_URI='neo4j+s://<your-uri>'"
echo "   export NEO4J_USER='neo4j'"
echo "   export NEO4J_PASSWORD='<your-password>'"
echo ""
echo "3. Run the demo:"
echo "   python neo4j_movie_demo.py"
echo ""

