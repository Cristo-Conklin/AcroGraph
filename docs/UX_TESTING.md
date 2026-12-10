# AcroGraph — Collaborative UX Testing

Current candidate: v0.11.5-rc1

Testing is voluntary. No deadline or support obligation.

## How to test locally

1. Download the repository as a ZIP from:
   https://github.com/Cristo-Conklin/AcroGraph/archive/refs/heads/main.zip
2. Extract the archive.
3. Open index.html in your browser.
4. If browser restrictions affect functionality,
   run a local HTTP server from the extracted directory:

   python3 -m http.server 8765 --bind 127.0.0.1

5. Open http://127.0.0.1:8765/

No GitHub CLI or application installation is required
if Python is already available.

## Explore

- [ ] Machine list active/inactive state.
- [ ] Expandable machine details.
- [ ] Notation author filters.
- [ ] Pose navigation and references.
- [ ] Transition explorer and rotation filters.
- [ ] Related movements and Query Lab.

## Flyer Studio

- [ ] Autoplay and playback controls.
- [ ] Previous, next and loop.
- [ ] Advanced controls visibility.
- [ ] Rotation and articulation accuracy.
- [ ] Compare sequential and compound execution.
- [ ] Check known machine representations.

## Free Fly

- [ ] Select starting pose.
- [ ] Select destination family.
- [ ] Execute available moves.
- [ ] Undo and reset.
- [ ] Save and recall paths.
- [ ] Check known-machine recognition.

## Graph Atlas / Canicas

- [ ] Convex graph arrows.
- [ ] Correct direction and closure.
- [ ] Sequential and compound representations.
- [ ] SVG and JSON export.
- [ ] Share links.

## Library and contributions

- [ ] Create a pose-only sequence.
- [ ] Edit pose and transition tokens.
- [ ] Enter native notation directly.
- [ ] Preserve unknown [?] operators.
- [ ] Export modified local JSON.
- [ ] Import JSON with Merge.
- [ ] Check conflict handling.
- [ ] Test contribution links.
- [ ] Copy email addresses and submission text.
- [ ] Open documentation and roadmap.

## General UX

- [ ] Desktop usability.
- [ ] Mobile usability.
- [ ] Browser compatibility.
- [ ] Unexpected or confusing controls.
- [ ] Favicon and visual consistency.

## Reporting template

Version:
Tester:
Browser / OS:
Area:
Machine or pose:
Steps to reproduce:
Expected result:
Actual result:
Suggested correction:
Screenshot or exported JSON:

Issues:
https://github.com/Cristo-Conklin/AcroGraph/issues

Please distinguish notation errors, rendering errors,
physical validation concerns and interface suggestions.
