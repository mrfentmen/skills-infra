#!/bin/bash

# Package and install terry-davis and psych skills
# This script copies the skills to the .agents/skills directory

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_DIR="$SCRIPT_DIR"
TARGET_BASE=".agents/skills"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Parse arguments
FORCE=0
for arg in "$@"; do
    case $arg in
        --force|-f)
            FORCE=1
            shift
            ;;
    esac
done

echo -e "${YELLOW}Packaging and installing skills...${NC}"

# Check if we're in a project directory
if [ ! -d ".git" ] && [ ! -f "package.json" ] && [ ! -f "Cargo.toml" ] && [ ! -f "requirements.txt" ] && [ ! -f "*.sln" ]; then
    if [ $FORCE -eq 0 ]; then
        echo -e "${RED}Warning: Current directory doesn't look like a project directory.${NC}"
        echo "Are you sure you want to install skills here?"
        read -p "Continue? (y/N): " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            echo "Aborted."
            exit 1
        fi
    else
        echo -e "${YELLOW}Warning: Force mode enabled, skipping project directory check.${NC}"
    fi
fi

# Create target directory if it doesn't exist
mkdir -p "$TARGET_BASE"

# Install terry-davis skill
echo -e "${GREEN}Installing terry-davis skill...${NC}"
if [ -d "$SKILLS_DIR/terry-davis" ]; then
    cp -r "$SKILLS_DIR/terry-davis" "$TARGET_BASE/"
    echo "  ✓ terry-davis installed to $TARGET_BASE/terry-davis/"
else
    echo -e "${RED}  ✗ terry-davis skill not found${NC}"
fi

# Install psych skill
echo -e "${GREEN}Installing psych skill...${NC}"
if [ -d "$SKILLS_DIR/psych" ]; then
    cp -r "$SKILLS_DIR/psych" "$TARGET_BASE/"
    echo "  ✓ psych installed to $TARGET_BASE/psych/"
else
    echo -e "${RED}  ✗ psych skill not found${NC}"
fi

echo -e "${GREEN}Installation complete!${NC}"
echo ""
echo "Skills installed:"
echo "  - $TARGET_BASE/terry-davis/"
echo "  - $TARGET_BASE/psych/"
echo ""
echo "To use these skills:"
echo "  1. Load them with: skill({ name: \"terry-davis\" }) or skill({ name: \"psych\" })"
echo "  2. Or they may trigger automatically based on your request"
echo ""
echo "To make these skills available globally, copy $TARGET_BASE/ to your home directory:"
echo "  cp -r $TARGET_BASE/ ~/"
echo ""
echo "To uninstall, simply remove the directories:"
echo "  rm -rf $TARGET_BASE/terry-davis $TARGET_BASE/psych"