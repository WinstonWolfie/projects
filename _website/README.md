The GitHub Pages workflow copies the configuration, pages, includes and layouts from
this folder into a temporary build source. It also protects Markdown notes from
Liquid in that copy, so notes do not need Liquid escape tags. Set the
repository's Pages source to **GitHub Actions**. Notes in non-hidden
directories are protected; root-level Markdown and Jekyll's special directories
are not. Local Jekyll builds also require preparing this build source first;
see the workflow for the steps.

Run the preparation tests with `python -m unittest discover -s _website`.
