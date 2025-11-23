# GitHub Upload Instructions

Step-by-step guide for uploading the L17 project to GitHub.

---

## Prerequisites

1. Git installed on your system
2. GitHub account
3. Project tested and working locally

---

## Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `L17-3D-Visualization`
3. Description: "Interactive 3D Visualization of Sentence Clusters with ML Pipeline"
4. Choose: Public or Private
5. **DO NOT** initialize with README (we have one)
6. Click "Create repository"

---

## Step 2: Initialize Git (if not already done)

Open terminal in your project directory:

```bash
cd /path/to/L17
git init
```

---

## Step 3: Configure Git (first time only)

```bash
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

---

## Step 4: Add Files to Git

```bash
# Add all files
git add .

# Verify what will be committed
git status
```

Make sure `.gitignore` is working - you should NOT see:
- `.venv/` folder
- `__pycache__/` folders
- `.env` files

---

## Step 5: Create First Commit

```bash
git commit -m "Initial commit: L17 complete ML pipeline with 3D visualization

Features:
- Interactive data generation with 5 domains
- K-Means clustering with quality metrics
- KNN classification with 18 configurations
- PCA from scratch using NumPy
- t-SNE with parameter experiments
- Interactive 3D visualization with Dash/Plotly
- Comprehensive results export"
```

---

## Step 6: Connect to GitHub

Replace `YOUR_USERNAME` with your GitHub username:

```bash
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/L17-3D-Visualization.git
```

---

## Step 7: Push to GitHub

```bash
git push -u origin main
```

If prompted, enter your GitHub credentials or personal access token.

---

## Step 8: Verify Upload

1. Go to your repository on GitHub
2. Check that all files are present
3. Verify README.md displays correctly
4. Check that sensitive files are NOT uploaded

---

## Troubleshooting

### "Permission denied" error
- Create a Personal Access Token at GitHub Settings > Developer settings
- Use token as password when pushing

### "Repository not found" error
- Verify the repository URL is correct
- Make sure you created the repository on GitHub first

### Large files rejected
- Check if any large files (>100MB) are being committed
- Add large files to `.gitignore`

### README not displaying
- Ensure file is named exactly `README.md`
- Check for markdown syntax errors

---

## After Upload

1. Add topics/tags to your repository
2. Write a proper repository description
3. Consider adding a license file
4. Set up GitHub Pages if you want to host documentation

---

## Keeping Repository Updated

After making changes:

```bash
git add .
git commit -m "Description of changes"
git push
```

---

**Happy coding!**
