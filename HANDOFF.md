# Handoff

Running notes for D.I. and for whoever picks this up next (Claude or a person).
Update this file at least once a week. Newest entry goes at the top of the log.

Last updated: 2026-12-16 (surveys, ratings page, shared lessons; all published)

## Start here on another machine (2026-12-16)

- Everything here is committed, pushed and published. Run `git pull` before editing.
- A clone made before 2026-12-09 must be cloned fresh first (see "History rewrite").
- **CPCC comes first.** It is D.I.'s full-time job, so list CPCC before Charlotte.
- Spelling names properly (capitals and spaces) is now part of the introduction instructions, linked to `name.html`. The ratings page lists CPCC first and says which listing to use.
- The survey pages give the delivery type of each section. There are no CPCC survey pages yet.

## Rate My Professors page (2026-12-15)

- New `rate-my-professors.html` (four listings, by school, counts dated), linked from both survey pages and the Common hub.

## ITSC 1110 course survey results page (2026-12-15)

- New `itsc1110/course_survey_fall_2026.html`: Fall 2026 course evaluation comments, sections combined, TA's name replaced. Linked as "Survey" in the ITSC 1110 menus (not on the generated syllabus page).
- Same for ITIS 3135: `itis3135/course_survey_fall_2026.html` (052 and 053 combined), "Survey" in the shared header. Both pages open with a note on why they're shared.

## One shared home page lesson (2026-12-15)

- New `home-page.html` replaces the separate ITSC 1110 and ITIS 3135 lessons; the two old files forward to it. Canvas was not changed (those courses have ended).

## Introduction instructions update (2026-12-15)

- `introductions.html`: course ID format (no spaces or dashes, ID and name bold), middle initial must carry to the display name, caption and alternate text rule, statement must not repeat bullets, Part 4 now includes ITSC1110, and a template plus three made-up samples with an anchored list.
- Matching wording and accurate alternate text on `introduction-annotated.html` and `introduction-example.html`. New `images/photo-placeholder.svg`.
- Later the same day: ITSC1110 introduction webpages now include the links line, and CLT Web is gone from the links line everywhere (instructions, samples, `web-standards.html`, `tools/standards-check.js`, both introduction checkers). Five links, four dividers.
- GitHub Pages only: new shared `github-setup.html` (two kinds of repos: `yourgithubid.github.io` for the home page, one repo per course). Webspace, FileZilla and VPN wording removed site-wide. The two old ITIS setup pages now forward to it so LMS links keep working. `standards-check.js` still recognizes old `webpages.charlotte.edu` addresses.

## 2026-12-15: FAQ rework and footer Contact link (local session)

- Footer link "Want a Recommendation?" on every root page is now "Contact", pointing at `faq.html#why-do-you-not-want-email`. The recommendation page is still there, linked from the FAQ and from the `common.html` list (which also gets a Contact link).
- `faq.html`: the contact question is renamed "How Do I Reach You, and Why Not Email?", the four contact entries (reach me, recommendation, independent study, teaching assistant) are at the top, and the Title Case failures are fixed.
- New FAQ entries for independent study and teaching assistant requests. Their rules are a first draft, so check the wording.
- Validator shows no failures on the FAQ, hub, home and recommendation pages.

## 2026-12-15: discussion boards explain why discussions beat email (local session)

- `discussion-boards.html` now says the boards are also called the class Q&A or the general discussion, and has a new "Why Use Discussions for Communication?" section (answers help everyone, faster replies, searchable, email only for personal matters).
- `itis3135/assignments.html` link text changed from "General Discussion Instructions" to "Discussion Board Instructions" so the name matches.
- Validator shows no failures on the discussion boards page.

## 2026-12-15: validator missed default-colored links (local session)

- The "link colors overridden" rule passed any page whose CSS had an `a` rule anywhere, even a scoped one like `header nav a`. A link in `<main>` that no rule touched kept the browser's blue/purple and was never called out.
- The rule now also asks the live page which links still read as the default blue (a browser hides a visited link's real color from scripts, but an untouched link reads as the default). It names up to three, with where they sit, and says to add a color rule plus the same color for `:visited`.
- Checked on a test page with the problem (fails, names the link) and with a `main a` fix (passes). No false positives on the teaching site's own pages.

## 2026-12-02: validator false positive on naming rules (local session)

- The "ids/classes use only lowercase letters, numbers and dashes" rules failed on every page with the Accumulus cloud, because its injected elements (`ACCUMD`, `accumulusDependency`) were in the live HTML being checked. Page rules now ignore injected validator elements.
- A failing "remove it" HTML rule now shows what it matched.

## How D.I. wants me to work

- Commit and push straight to `main` on `divonbriesen/teaching`. No pull requests, no waiting for approval, so everything is final on GitHub.
- Skip the chatter about pull requests, subscriptions and verification. Do the work, say what changed in a few lines.
- Keep this file current. Add everything that matters at least once a week.
- Hard-to-undo things outside this repo (deleting, other repos, sending messages to other people) still get a check first.
- Site copy follows the voice rules in `CLAUDE.md` (no em dashes, plain words).
- This repo is public. No student names, usernames, site addresses or results in files, code comments or commit messages. Use made-up examples.

## Log

### 2026-11-30

- Validator: a linked stylesheet that doesn't load now fails "stylesheets in styles/", "page has CSS" and the personal site's "own styling" check, and the message names the file. Before this, the first and last passed on the link alone. Tested in the browser with a missing and a working stylesheet.
- The grading toolkit's copy of the checker got the same fix. It had also been crashing on every site since the 23 November business card rule, whose `match_pattern` uses a look-behind Python can't compile. That is handled in the toolkit; `rules.json` is unchanged.

### 2026-11-25

Calendar (Google Calendar, primary):
- Spring 2027 sections are all on the calendar: H153, H160, H170, H619H, H620H (recurring), N816H and WEB-250-N850 (all-day spans), H270 (Fri 1/15/2027, 9:30-10:50 AM, Levine 1307).
- H255 was removed (not teaching it). A reminder is set for Tue 12/1/2026, 9:00 AM: check that H255 is not in MyCollege.
- 2026 Fall Information Technology Potluck Sign-Up Sheet: Tue 12/8/2026, 12:00-2:00 PM, LT-5123. Invite sent to di.vonbriesen@cpcc.edu (D.I.'s work address). The event has an auto-added Meet link that isn't needed.

Fizz Buzz (WEB115), all merged to `main`:
- New instructions page: `web115/fizzbuzz-instructions.html`, linked from `web115/assignments.html`. Source spec was the old WEB 115 "Everything Page" Google Doc (marked invalid since 29 Aug 2024, used as the spec on purpose).
- Rules for pages `fizzbuzz0.html` to `fizzbuzz4.html` are in `standards/rules.json` (course site, `pages`). The labs build on each other, so the checks are cumulative.
- Every page: h2 says exactly "Fizz Buzz N" or "FizzBuzz N" (capital B if no space); own .js file linked; h3 greeting with id `greeting` that says welcome and ends in `!`; first, middle and last name fields with dashed ids (`first-name`, `middle-name`, `last-name`; underscores, camelCase and `middle-initial` fail); placeholders or labels.
- Middle field is asked for as "Middle Name (or initial)". The greeting uses only its first letter, capitalized, plus a period.
- Fizz Buzz 1 to 4: name fields must be on one line, in order, with no block tags (div, p, br...) between them. Fizz Buzz 1 to 3 need at least 5 form inputs.
- Fizz Buzz 1: pop-up prompt and even/odd message are gone; second line has a start and an end number (prefilled 1 and 140).
- Fizz Buzz 4: at least 12 fields (3 names, start, end, 3 divisors, 3 words, a blank "nothing divisible" field), end number prefilled 125.
- WEB250 has no Fizz Buzz work. The M09 entry was removed from `web250/assignments.html`, so its module list jumps from M08 to M10.

Validator (`tools/standards-check.js`):
- A heading check can now set its own regex flags (default stays case-insensitive). Used to enforce the capital B in "FizzBuzz".
- The PAGE RULES header now reads "in WEB115" (course id capitalized) instead of "on web115".
- Rule labels in the Fizz Buzz rules were shortened to plain wording.

Tested against three live student course pages: the id, h2, greeting and one-line checks behave as intended. Method: headless Chromium (Playwright), loading each live page with `tools/standards-check.js` and `standards/rules.json` served from the local clone, then reading the report panel.

Later on 2026-11-25: id naming rule changed to dashes only (best practice), every id and class name on a Fizz Buzz page must use only lowercase letters, numbers and dashes (new check; the validator html check now accepts a `flags` option), and the middle field id is now `middle-name` (was middle_initial / middle-initial). Student Fizz Buzz pages that use underscores now fail the id checks until they are renamed.

New page: `coding-standards.html` (root). Starts with the id/class dash rules, JavaScript naming, file names, then self-documenting code. Registered in `common.html`, `standards.html` and `sites.common.match_files` in `standards/rules.json`, and linked from the Fizz Buzz instructions. Not yet run through the Vicunadator.

Validator and standards updates, later on 2026-11-25:
- New general rules in `tools/standards-check.js` (every page): every image has an alt attribute (`alt=""` is fine for decoration), and alt text isn't a file name or a bare "image". Favicons and Accumulus's own images don't count. Tested in the browser on good and bad samples.
- The W3C HTML and CSS validators are retired in favor of Accumulus (the cloud) and the Vicunadator (the llama). Removed the "HTML validation link, and a CSS validation link" footer line from `web-standards.html` and the "CSS validates" item from the review checklist in `peer-reviews.html`. Still mentioning the W3C validators: `resources.html` (two links), `validation.html` (one sentence), `web215/assignments.html` (the JS assignment that builds the validation links), and a student quote in `peer-reviews.html`. Decide what to do with those.
- Secondary nav definition (in `web-standards.html`): it is for any assignment that isn't meant to be part of the course site (no common header, footer or CSS), like the hobby site, the mascot company and the crappy page. The `itis3135/` instruction pages still describe it as "links leaving the course site".
- Google Doc "Everything Web Work Document" reviewed. Still open from it: no spelling and grammar rule, no "school or work appropriate" rule, no performance rule, no "test on a real server" note, and the doc's title, footer and brand wording disagrees with the repo (the repo wins).

New page: `tech-setup.html` (root, listed in `common.html` and `sites.common.match_files`). Required software (VS Code with Live Server, two browsers, GitHub Desktop, an image editor), turning on file extensions, showing hidden files, and a quick check. No VPN or FileZilla, since D.I. dropped them. Browsers: Chrome plus Edge or Firefox for primary work, with a note that Safari tends to be problematic. Assumption to confirm: GitHub Desktop being required. Still mentioning the VPN and FileZilla: `itis3135/webspace_setup_instructions.html` (the whole page) and the FileZilla question in `itis3135/faq.html`; `web-standards.html` still lists "your webspace" as the first footer link.

## Planned for after the term ends

Remove the university webspace setup (D.I. will give the go-ahead). Everything that mentions it, so the removal is complete:
- `itis3135/webspace_setup_instructions.html` (the whole page, M0G) and its link in `itis3135/assignments.html` (line ~106).
- The FileZilla and VPN question in `itis3135/faq.html` (the list entry near line 46 and the answer near lines 217-232).
- Webspace wording in `itis3135/home_page_instructions.html`, `itis3135/about_page_instructions.html`, `itis3135/mascot_instructions.html`, and the `itsc1110/` pages (`course_site_instructions.html`, `assignments.html`, `home_page_instructions.html`).
- `web-standards.html`: "Your webspace" as the first of the seven footer links, the root-site paragraph, and the "absolute URL back into your own webspace" rules.
- `standards/rules.json` (`webspace root` site match) and the matching host-aware code in `tools/standards-check.js` (around line 829).
Note the footer link count (seven) and any rule that depends on it would change too.

## Open items

- Start number default on Fizz Buzz 4 is 1. D.I. hasn't confirmed it.
- WEB250 module list has no M09. Decide whether to leave the gap or put something there.
- The validator reads the page only, not JavaScript. Left to peer reviewers: the 140 lines, divisor variables, `checkDivision`, 7 and BANG, no brute force, the blank field, one word per field, the capital middle letter.
- The one-line name check is HTML only. CSS that lines up block elements isn't seen. The start/end line has no layout check (those fields have no required ids).
- Nothing checks that the middle field's label says "Middle Name (or initial)". Add a check if wanted.
- No student page has the start/end fields yet, so the 12-field rule for Fizz Buzz 4 hasn't passed on a real page.
- Confirm the new instructions page loads on the live site (GitHub Pages).

## Environment notes

- `docs.google.com` and three student GitHub Pages hosts were added to the Default cloud environment's allowed list. They stay for all future sessions. Remove any that aren't wanted in the environment settings.
- Google Docs export links redirect to a blocked `googleusercontent.com` host. The `/mobilebasic` view of a doc works.
- `CLAUDE.md` lists older open decisions (history merge, itis3135 switching to the shared validator, site-detection behavior, repo name). None were touched.

## History rewrite (2026-12-09)

- The commit history was rewritten to remove student names. Every branch has new commit ids, and the old ones no longer exist here.
- Before doing anything in a clone, run `git fetch origin` and `git reset --hard origin/main` (or clone fresh). Never push an old clone: it would bring the old history, and the names, back.
- Keep names, usernames and site addresses of real students out of commit messages and code comments. Use made-up examples.

## Personal page course links (2026-12-09)

- The personal home page rule changed from "exactly one link to the course site" to "at least one". Links to other courses and other relevant pages are fine. Changed in `tools/standards-check.js`, in the toolkit checker, and in the three instruction pages. The checker cannot tell which course a student is in, so a link to any course folder passes. The Canvas assignment text for the ITSC 1110 final website still says "Exactly one link" and needs the same edit.

## Spring 2027 syllabi (2026-12-15)

- Added `itsc1110/syllabus.*` and `itis3135/syllabus.*` (web page, PDF, Word) with a Syllabus link in each course menu.
- Edit `<course>/syllabus.md`, then run `python3 tools/make-syllabus.py`. Do not edit the generated files.
- One syllabus per course covers all its sections. The university wants it posted one week before classes (January 4, 2027), and the Canvas copy should match.
