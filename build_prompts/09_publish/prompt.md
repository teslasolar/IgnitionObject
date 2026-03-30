# 09 PUBLISH
Create .github/workflows/pages.yml: on push, run renderer, deploy.
Steps: checkout, setup python, run html_writer.py, deploy docs/.
Remove deleteme.md from repo. Git add all new files.
Commit with message referencing Konomi Standard + heptahedron.
Push to branch. Create PR if requested. Tag v0.1.0 if requested.
