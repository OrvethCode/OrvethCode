# Install OrvethCode Bento

1. Sign in to GitHub and open https://github.com/OrvethCode/OrvethCode. If it does not exist, create a public repository named `OrvethCode` under the `OrvethCode` account and initialize it with a README.
2. Back up your existing README if you wish to keep it.
3. Upload the supplied `README.md` and `assets/` folder to the root of that repository on its default branch (replace the existing README). GitHub's web upload supports dragging files and folders; alternatively use a local clone and git.
4. Commit your changes. Visit https://github.com/OrvethCode and check the profile in light and dark mode.

Required files: README.md, assets/bento-dark.svg, assets/bento-light.svg.

Optional: `generate.py` is the editable source for both SVGs. Run `python3 generate.py` after modifying it, then commit the changed SVGs. No API, external image host or dependencies needed. The pixel arrow is decorative, not a contribution chart. The actual GitHub contribution chart is displayed separately by GitHub. No fabricated statistics or real name/contact details are included.

The SVG graphics are static. The two navigation links under them are real HTML links. If the automatic theme switching does not match your GitHub theme, the fallback is the dark image; the design can be made fixed by keeping only the `<img>` element in the README.
