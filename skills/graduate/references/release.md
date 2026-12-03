# Moving the entries at release

The commit that releases a version changes CHANGELOG.md like this, in the format of `../../../shared/changelog.md`:

1. Move every `[Unreleased]` entry under `## [X.Y.Z] - YYYY-MM-DD` (today's date), keeping the groups.
2. Add the summary sentence under the heading.
3. Leave `## [Unreleased]` empty above it.
4. Update the links at the end of the file, if it has them:
   - `[Unreleased]` compares the new tag with HEAD;
   - the new version compares the previous tag with the new one.
