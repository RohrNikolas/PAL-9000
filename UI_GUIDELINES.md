# PAL 9000 UI Guidelines

**Status: Active standard.** These rules apply to every new screen and every
revision of an existing screen. The former PowerPoint is historical context
only and does not constrain layout, styling, or interaction decisions.

## Purpose and scope

Use this guide when adding or changing any app screen, dialog, button, form,
file area, chart, or navigation element. The goal is a calm, consistent,
professional app that is easy to understand and hard to use by mistake.

This file is the authority for UI decisions. If another project document or
old reference disagrees with it, follow this file and update the conflicting
document. [UI_REPLICATION_PLAN.md](UI_REPLICATION_PLAN.md) is retained only as
historical background; its measurements and instructions are not requirements.

## Design principles

1. **Make the next action obvious.** Give each screen one clear heading and a
   clear primary action. Group related actions with the content they affect.
2. **Use consistent patterns.** The same kind of control should have the same
   size, spacing, wording, placement, and behavior throughout the app.
3. **Use space to show relationships.** Keep related items close together and
   use larger gaps between separate groups. Align related content to shared
   edges.
4. **Show useful feedback.** Make empty, loading, selected, success, and error
   states clear. Do not leave the user guessing whether an action worked.
5. **Protect user data.** Explain destructive actions, ask before deleting
   records or managed files, and make it clear when an action copies or
   deletes a file.
6. **Prefer clarity over decoration.** Every color, icon, border, and control
   should help identify content, state, or an action.

## Feature Preservation and Backward Compatibility

This rule applies to all future development in this repository, including UI
changes, refactoring, architecture, bug fixes, dependencies, shared components,
pages, settings, plots, file handling, and data persistence.

1. Existing functionality is protected by default.
2. Never remove or disable an existing feature without explicit user authorization.
3. Never silently replace an existing interaction or workflow with a different one.
4. Preserve all existing capabilities of a modified component unless the user
   explicitly requests otherwise.
5. Before implementing changes, inspect affected components and identify their
   existing functionality and dependencies.
6. Preserve the original behavior when refactoring.
7. Ensure existing functionality continues to work when introducing new features.
8. Fix the underlying problem without unnecessarily changing unrelated behavior.
9. If an existing feature conflicts with a requested change, stop and ask the
   user before sacrificing either feature.
10. Test existing functionality affected by a change, not just the new feature.

## Spacing and alignment

### Standard spacing scale

Use an **8 px base rhythm**, with 4 px steps for small adjustments. This is the
app's standard. These are logical UI pixels; CustomTkinter applies the app's
configured scaling.

| Token | Value | Typical use |
| --- | ---: | --- |
| `space-1` | 4 px | Fine adjustment inside a control |
| `space-2` | 8 px | Gap between a label and its control; compact item gap |
| `space-3` | 12 px | Padding inside a button or compact card |
| `space-4` | 16 px | Gap between related controls or content groups |
| `space-6` | 24 px | Page side gutter and separation between major groups |
| `space-8` | 32 px | Separation between major page regions |

Rules:

- Use the same gap for elements with the same relationship. For example, all
  cards in one list should use the same gap, and all page headers should align
  with the page content below them.
- Keep left/right and top/bottom padding equal when the content has no reason
  to be visually weighted in one direction. If different padding is needed,
  use it consistently and align it to the spacing scale.
- Do not add one-off pixel values to fix a local alignment problem until the
  parent layout, shared edges, and neighboring gaps have been checked.
- Use the same content gutter on each page. Do not let headings, selectors,
  cards, and upload areas drift horizontally between screens.
- Keep controls in a row aligned by their center line or baseline. Keep cards
  in a list aligned to the same left and right edges.
- Use the spacing tokens defined in the shared UI code; avoid repeating
  unexplained spacing numbers across page modules.

## Actions and buttons

### One control for one action

- Do not show two controls in the same screen or window that perform the same
  action on the same content. Choose one canonical control and remove the
  duplicate. This rule applies to buttons, clickable drop areas, and menu
  commands, not only to two identical-looking buttons.
- Apply this to add, edit, delete, download, export, and back actions. For
  example, do not put an **Add flight** `+` in both the rocket header and the
  Flights section header when both create a flight for that rocket.
- Upload drop areas must not contain a separate plus button. Clicking anywhere
  in the drop area opens the native file picker; dropping an accepted file
  onto the area imports it. The text in the area explains the file type and
  destination. These are the two ways to use one upload area, not two separate
  visible add controls.
- Do not add a second **Add** or `+` button beside a clickable upload area
  when both open a file picker for the same content. Keep a section's collapse
  chevron because collapsing and importing are different actions.
- Keep a repeated control only when it acts on different content or a clearly
  different destination. Document the reason so it is not mistaken for a
  duplicate.

### Button hierarchy

- Use one primary action in a focused screen region. Give it the strongest
  visual emphasis.
- Use secondary buttons for supporting actions such as Cancel or Back.
- Keep destructive actions visually distinct and away from the primary action.
  Confirm deletion and state what app-managed information will be removed.
- Use a text label for actions whose meaning may not be obvious. Icon-only
  buttons are for familiar actions; provide a tooltip or accessible label.
- Keep button height, corner radius, icon size, label style, and horizontal
  padding consistent across the app.
- Use action words that describe the result: **Add flight**, **Import PDF**,
  **Download**, **Delete**. Avoid vague labels such as **Go** or **Do it**.
- Do not use a plus icon for actions other than adding or creating something.

## Page structure and components

- Give each screen one clear page title. Use section headings below it to
  describe groups of content.
- Place a page-level action beside the page title only when it applies to the
  whole page. Place a contextual action inside the section or item it affects.
- Use the same card padding, corner radius, border treatment, and title layout
  for cards with the same role.
- Keep section headers stable when sections expand or collapse. Use one
  consistent chevron style and direction to show expanded state.
- In a collapsed panel, keep the title on the left and the add and expand/collapse
  controls in separate boxes on the right. Center the title and controls
  vertically within the header, and leave enough right inset that both buttons
  remain visually inside the panel outline. Keep these positions unchanged
  when the panel expands.
- For Flight Data inside a flight detail, use one collapsible **Flight Data**
  section per flight. List each imported dataset directly inside it, including
  its name and charts. Do not make each dataset a nested dropdown or accordion.
  The section's chevron collapses or expands all datasets for that flight at
  once. Each flight's Flight Data section can be collapsed independently.
- Make click targets large enough to use comfortably. A recommended minimum
  target is 36 by 36 px for icon buttons, with extra spacing between nearby
  destructive and non-destructive actions.
- Keep list rows and gallery cards aligned. Use a consistent number of gallery
  columns when the available width allows it; reflow cleanly when it does not.
- Make upload areas visually distinct from stored content. State the accepted
  file types and the intended destination before import.

## Dropdown and cascading-menu behavior

Use the shared `CascadingSelector` for dropdowns throughout the app, including
rocket, flight, file, and destination choices. The settings window, telemetry
USB port selector, and rocket status control on Fleet > Rockets use
CustomTkinter's standard `CTkOptionMenu`.
Keep both styles tied to the active PAL 9000 theme;
the VS Code reference informs layout and interaction only.

- Open a compact floating panel below its trigger, with a subtle border,
  rounded corners, consistent row height, and aligned text.
- Keep item labels left-aligned. Place optional icons at the left, keyboard
  shortcuts at the right, and submenu chevrons at the far right. Disabled
  entries remain readable but cannot be activated.
- Highlight the whole row on hover. Hovering a row with children opens its
  submenu immediately to the right and moving to another parent row switches
  the submenu without closing the menu tree. Keep the parent row highlighted
  while its submenu is open.
- Use a thin, theme-colored separator to divide related groups when the menu
  contains distinct actions and choices.
- Keep leaf commands clickable and preserve their existing callbacks. Escape,
  an outside click, and leaving the complete menu tree close the menu.
- Keep each panel entirely on-screen. If there is not enough room to the
  right, shift the menu group so no panel extends beyond the screen edge.
- Keep menu buttons inside the panel's content area. Reserve room for the
  scrollbar and any child-menu arrow so labels and buttons do not cross the
  panel's right border.
- Use consistent panel width, row height, text inset, and row spacing at every
  menu level. Child menus should line up with the parent row that opened them.
- Limit tall menus to a useful maximum height and scroll their contents. Do
  not shrink rows or text until the menu becomes difficult to use.
- Leave visible padding between the first/last row and the rounded panel
  border. In particular, retain a clear lower inset so the bottom border and
  both lower rounded corners remain visible when the menu is open or resized.
- Calculate popup bounds using the actual display and widget scaling. Recheck
  the right and bottom edges at different scaling settings and when the menu
  opens near a screen edge.
- When a menu closes or an accordion collapses, its border must not be clipped
  by an overlapping child, neighboring frame, or incorrectly sized popup.
- Keep the hover, selected, disabled, and child-arrow states visually clear
  without changing row height or making content protrude beyond the panel.

## Image and media galleries

An imported JPG, PNG, or WEBP must be visible as an image preview while
browsing. A solid blue placeholder is not an acceptable final gallery tile for
a photo.

- Show a thumbnail in every place the app browses images: the Media page,
  rocket-level All Media view, and the flight-detail Pictures section.
- Generate thumbnails from the app-managed image copy. Do not require the user
  to open the image or launch another program just to see it in the gallery.
- Use a responsive masonry (waterfall) layout for image galleries, similar to
  the natural flowing image arrangement in the Photos app. Keep the column
  widths and gaps consistent, then let each tile's height follow its image's
  aspect ratio so portrait and landscape photos form a varied, balanced grid.
- **Confirmed:** preserve each image's proportions and show the full photo.
  Never crop or stretch it to fill a tile; use a neutral letterbox background
  only when a bounded tile height is needed.
- Keep filenames readable in a consistent caption area. Place selection
  checkboxes in the same corner on every gallery card, with enough inset that
  they do not cover the main subject.
- If an image cannot be previewed, show a neutral error tile with the filename
  and a short preview-unavailable message. Do not silently replace it with a
  generic blue card.
- Do not stretch an image to fill a card. Keep masonry column widths and gaps
  uniform within a gallery while allowing tile heights to vary with image
  proportions. Reflow the column count as the window width changes.
- Videos must remain identifiable as videos and must not be presented as still
  photos. Use a clearly labeled video tile and support real playback in the
  integrated media viewer. Video decoding must stay isolated from the UI
  thread; do not extract preview frames for gallery tiles.

## Typography and writing

Use the Aptos family and the following app-wide type scale. Apply changes to
the whole scale together; do not tune a single screen with unrelated sizes.

| Text role | Standard size | Weight and use |
| --- | ---: | --- |
| Page title | 28 px | Bold; one per screen |
| Section title | 18–20 px | Semibold or bold |
| Body and control text | 14–16 px | Regular; readable at normal scaling |
| Supporting text | 12–13 px | Regular; secondary information only |
| Status badge | 12–14 px | Medium; short status text |

- Use sentence case for titles, buttons, and messages.
- Keep labels short and specific. Use the same term for the same action on
  every screen.
- Explain what will happen before a destructive action. Keep confirmation
  messages direct and name the affected item or file count.
- Avoid using color alone to communicate status. Include a readable status
  label as well.
- Check that translated labels fit without clipping or hiding important
  actions. Allow buttons or dialogs to grow when a translation is longer.

## Color, states, and icons

- Refine the current dark charcoal and blue visual identity. Keep the existing
  base colors (`#242424` background, `#2B2B2B` surface, `#1F6AA5` accent) as
  the default dark palette while moving them into semantic shared tokens.
- Define semantic colors for primary action, secondary surface, border,
  normal text, muted text, success, warning, and destructive action. Use the
  shared color definitions instead of inventing a new hex value in a page.
- Keep text readable against its background in Light and Dark appearance
  modes. Check normal, muted, disabled, selected, hover, and focus states.
- Keep status meanings consistent: Flying is green, Retired is red, and In
  Repair is yellow unless a design review approves a change.
- Use the supplied icon family. Keep icon dimensions and visual weight
  consistent. Do not use an icon with a different meaning to decorate a
  control.
- Show a visible focus state for keyboard users. Disabled controls should
  look inactive and should not respond to clicks.

## Forms, file handling, and feedback

- Keep labels next to the fields they describe. Make required information
  clear before the user submits a form.
- Preserve entered values when an error can be corrected without closing the
  form.
- Before importing, make the destination clear: rocket, flight, and file
  category where relevant.
- Make the whole upload drop area clickable and keep it registered as a
  drag-and-drop target. A click opens the native file chooser filtered to the
  accepted extensions; a drop imports the matching files. Ignore or clearly
  reject unsupported file types.
- Show accepted file extensions in the upload area or file picker. Reject an
  unsupported type with a short message that lists accepted types.
- Show an empty state that says what belongs there and how to add it. Do not
  leave a blank panel when there is no content.
- Confirm successful imports, exports, downloads, or deletes when the result
  is not otherwise visible.
- Keep error text understandable. Do not show a raw traceback to a user.
- Distinguish an app-managed copy from the original file when explaining
  download and delete behavior.

## Window size, scaling, and accessibility

- The app should remain usable at its minimum supported window size and when
  the user changes UI scaling in Settings.
- Let content areas grow and scroll. Do not allow dialogs, buttons, or labels
  to overlap or disappear when the window is resized or translated text grows.
- Keep related controls together when the window is resized. Do not solve
  overflow by shrinking body text until it is hard to read.
- Ensure important actions can be reached with the keyboard. Keep focus order
  in the same order as the visible content.
- Use text labels or accessible names for icon-only controls, and do not rely
  on hover alone to explain a critical action.
- Check that pop-up menus and dialogs stay on-screen and do not cover the
  control that opened them in a confusing way.

## Review checklist for every UI change

Before considering a screen change complete, check that:

- The page has a clear title and visual hierarchy.
- Matching margins, gaps, control sizes, and card treatments are consistent.
- There is only one control for each action in the same context.
- Upload areas have no plus button, open the file chooser when clicked, and
  accept file drops.
- Cascading menu panels and their lower rounded corners remain fully visible;
  buttons and labels stay inside the panel at supported scaling levels.
- Flight Data datasets are displayed directly inside one collapsible section
  per flight, without a separate dropdown for each dataset.
- Photo galleries show actual image previews with preserved aspect ratios.
- Primary, secondary, and destructive actions are easy to distinguish.
- Empty, selected, hover, focus, disabled, success, and error states are
  understandable where they apply.
- Long labels, translated text, and supported scaling do not clip content.
- File types and destinations are clear before import.
- Any destructive action explains its effect and asks for confirmation.
- The screen follows the agreed user workflow and these guidelines. Old slide
  layout or styling is not a reason to keep an awkward control or spacing.

## Decisions now in force

- Use the 8 px base spacing rhythm and 4 px fine steps.
- Refine the current dark charcoal and blue style; prioritize clarity,
  consistency, and professional finish over historical slide matching.
- Use Aptos with the shared type scale above.
- Use concise but specific action labels, such as **Add flight**, **Import
  PDF**, and **Download**, so controls remain clear without unnecessary words.
- Show the entire photo in its thumbnail, preserve its proportions, and use a
  neutral letterbox background. Use clearly labeled video tiles and support
  real playback in the integrated viewer. Keep decoding off the UI thread and
  do not extract preview frames for gallery tiles.

If a genuinely new design decision is needed, choose the option that best
follows the principles above, document it here, and keep all other project
documents consistent with the decision.
