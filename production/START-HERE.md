# Christmas at 8:30 | Preflight and pilot • v2

**Begin with the four-shot pilot.** This folder replaces the earlier starter bundle for a fresh production. Extract the ZIP into its own folder. Point Claude at this folder alone. Use this version's CLAUDE.md for project instructions. If another folder already contains work, retain its ledger, logs and takes. Reconcile by shot ID before moving forward. Do not drop an empty v2 log over live production data.

## First message for Claude

> Work in the Christmas-at-830-v2 folder only. Read START-HERE.md, CLAUDE.md, PROJECT-STATE.md and RUN.md. Perform the offline check. Inspect model availability for this account, permitted reference types and current costs without uploading, generating or spending. Check for previous jobs on both routes. Prepare Q001, Q012, Q048 and Q120 only. Report missing rights, reference files, voice material, technical issues and the pilot quote in one response. Do not submit jobs or start the rest of the film on this request.

## Which CSV do I use?

| File | Purpose | Who changes it |
|---|---|---|
| Edit.csv | What belongs onscreen, from the first frame to the exclusive end frame. Includes action, lens, words and sound. | Editor when revising a cut. |
| Shot-Log.csv | Work performed on each slot. Includes phase, exact asset order, status, variant, provider ID, QC, cost and accepted path. | Operator and reviewer throughout production. |
| Queue.json | Inputs and prompt sent for each generation. | Operator when revising the inputs. |
| Ledger.json | Request IDs and estimated reservations for the optional API route. Created during use. | The API runner. Reconcile interruptions with the provider. |

Join Edit.csv **id** to Shot-Log.csv **shot** and Queue.json **id**. For example, Q012 starts at 00:02:45, covers frames 3960 through 4319 and ends just before frame 4320. Edit.csv uses the scene title in scene. Shot-Log.csv has the number in scene and name in title. Keep both files. A single accepted output can have multiple archived attempts. Keep the attempts and their costs separately.

Use a CSV-aware editor. Preserve UTF-8 and the timecodes as text. Close the CSV during generation. The runner updates its own API rows and does not manage MCP jobs. Keep filenames, headers and Q-numbers unchanged. The check compares timing, actions, cast and reference order. It cannot see provider-side activity.

## Before spending

1. From the extracted folder run `python Run.py check`. This is local and free. It checks the project files. It cannot certify account access, media content, consent, voice quality or price.
2. Check Seedance 2.5 Draft at 480p, 16:9, 15 seconds, audio on, with the actual account, region and route. Higgsfield's [September Draft Mode announcement](https://higgsfield.ai/creator-hub/changelog/2026-09) listed a US exclusion. Confirm current availability before paying for training. If unavailable, pause paid work and report it. Never switch engines silently.
3. Pick one route. Use Claude with Higgsfield MCP by preference. The optional API runner requires its own credentials, direct media bindings, approval and estimate. See RUN.md. The MCP workflow must follow the review rule itself. Run.py can only enforce it on its own API and assembly commands.
4. Confirm permissions and clean samples. The pilot uses Will, Nicole, Mae and Oscar. **Mae speaks first in Q048.** Review Mae A012 as a candidate. Will and Nicole's reference links identify recordings. No isolated lead voices are included. Check whether the selected service supports the intended references before creating them. Do not paste album pages as API input or share a filled Bindings.json.
5. Quote the 60-second pilot separately. The full run is 1,785 generated seconds including the pilot, plus 15 local seconds. Keep training, stills, voice work and retries separate. The [API rate table](https://open.higgsfield.ai/models/bytedance/seedance-2.5/reference-to-video/api-reference) is separate from MCP credit quotes.

## Prepare just these pilot assets first

| Shot | Image references in order | Voice order | Review test |
|---|---|---|---|
| Q001 | Set_card_Dec, Oscar_1 | None | No tie. Check eye macro and blank cards with Titles.ass. Confirm studio wording before finishing. |
| Q012 | Set_library_Dec, Nicole_1, Will_1, Prop_Card | Will, Nicole | Will starts. Four turns. The card matches Q011. Check both faces and pauses. |
| Q048 | Set_dining_Dec, Nicole_2, Will_2, Mae_1, Oscar_1 | Mae, Nicole | Three distinct people, one cat, convincing linen movement. Will stays silent. |
| Q120 | Set_hall_June, Oscar_6, Prop_Bell | None | Summer, blue tie, one bell sound at actual paw contact. The edit fades to black. |

These are **13 distinct image bindings and three voices**. Set and costume names are specifications. The project contains no trained identities or prepared voice samples. Use the actual resolved asset labels in the live interface. Test that the provider honors the assigned order.

## Review and resume

For each successful shot, save the selected clip in takes/ using its Q-number. Inspect the entire take with headphones and the intended neighboring cut or reference frame. In Shot-Log.csv, complete the existing row only after review. The following is an example for Q012.

| Field | Example |
|---|---|
| status | Accepted |
| picture_qc | Pass |
| sound_qc | Pass |
| edit_qc | Pass |
| accepted_file | takes/Q012.mp4 |

Record route, job_record, version and actual cost with its unit when known. Do not use the example as a review result. The API runner writes Submitted and Downloaded. Neither counts as acceptance. For MCP, enter progress and service IDs yourself or have the production agent do it. On a defect, set status to Hold and record a timecode and fix in next_action. Never automatically resubmit. Keep originals, resolve charges and use approved replacements.

The full paid API command checks the four accepted records and files before starting the remaining 115. A missing receipt or pending submission requires reconciliation. Planning is allowed before acceptance. Once all 119 generated shots have passed review, check Q119 locally with `python Run.py cards` and verify its billing. Place the isolated mono 48 kHz MEMO80.wav from Q080 in the root, longer than 1 and shorter than 13 seconds. Q083 has room tone only until assembly. Use `python Run.py assemble` for the review cut. Archive previous output first.

## What was tested

All 120 editorial slots were checked against both CSVs and the queue. An offline simulated provider exercised submit, restart, review, budget and duplicate protection. The assembly test used synthetic stand-ins and reused identical normalized slots. The result was 43,200 frames, 24 fps, both streams 1,800 seconds. These tests used no live generation. Review actual output for performance, caption timing, color, room tone, loudness, title spelling and audience-facing disclosure.
