#!/bin/bash
# Quick deployment helper script

echo "🚀 Django Resume Deployment Helper"
echo ""

# Check if git is initialized
if [ ! -d .git ]; then
    echo "📦 Initializing Git repository..."
    git init
    git add .
    git commit -m "Initial commit: Django resume site"
    echo "✅ Git repository created"
    echo ""
fi

echo "Choose deployment platform:"
echo "1) Render (recommended)"
echo "2) Railway"
echo "3) Fly.io"
echo "4) Skip (manual deployment)"
echo ""
read -p "Enter choice [1-4]: " choice

case $choice in
    1)
        echo ""
        echo "📋 Render Deployment Steps:"
        echo "1. Push code to GitHub:"
        echo "   git remote add origin <your-github-repo-url>"
        echo "   git push -u origin main"
        echo ""
        echo "2. Go to: https://render.com"
        echo "3. Click 'New +' → 'Web Service'"
        echo "4. Connect your GitHub repository"
        echo "5. Render will auto-detect settings from render.yaml"
        echo "6. Click 'Create Web Service'"
        echo ""
        echo "✅ Your site will be live in ~2 minutes!"
        ;;
    2)
        echo ""
        echo "📋 Railway Deployment Steps:"
        echo "1. Push code to GitHub:"
        echo "   git remote add origin <your-github-repo-url>"
        echo "   git push -u origin main"
        echo ""
        echo "2. Go to: https://railway.app"
        echo "3. Click 'New Project' → 'Deploy from GitHub repo'"
        echo "4. Select your repository"
        echo "5. Set environment variable in Railway dashboard:"
        echo "   DEBUG=False"
        echo ""
        echo "✅ Your site will be live in ~2 minutes!"
        ;;
    3)
        echo ""
        echo "📋 Fly.io Deployment:"
        if ! command -v flyctl &> /dev/null; then
            echo "Installing Fly CLI..."
            brew install flyctl
        fi
        echo ""
        echo "Running fly launch..."
        flyctl auth login
        flyctl launch
        echo ""
        echo "Deploying..."
        flyctl deploy
        echo ""
        echo "✅ Deployment complete!"
        ;;
    4)
        echo ""
        echo "ℹ️  Manual deployment:"
        echo "See README.md for detailed instructions"
        ;;
    *)
        echo "Invalid choice"
        ;;
esac

echo ""
echo "📖 For more details, see:"
echo "   - README.md (full documentation)"
echo "   - QUICKSTART.md (quick reference)"
