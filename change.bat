@echo off
git remote remove origin 2>nul
git remote add origin https://github.com/sneha636ki-tech/Horror-stories.git
git add story.txt
git diff --cached
git commit -m "Update horror story"
git push -u origin main
pause
