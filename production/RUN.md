# Christmas at 8:30  /  Technical reference

Read START-HERE.md for the v2 pilot review and handoff steps before running this workflow.

**For Claude with file access**  Extract this folder. Open it in a session with the requested Opus model, Blender access and the Higgsfield connector. Paste the instruction below.

> Read Mega-Prompt.txt as my production brief. Work in this extracted folder. Use the supplied Queue.json and Chateau.blend. Run the free preflight, verify approved identities and voice sources, and show the live quote and any missing permissions in one message before paid work. Use one generation route. Resume from the job log, complete the authorized workflow and verify the 30-minute cut. Do not publish.

**For a text-only handoff**  Use the entire Mega-Prompt.txt. It contains the reference links, selected cast, operating instructions and all 120 timed beats. A chat without the tools can prepare instructions only. The package contains no live credentials, paid jobs, finished footage, trained identities, captured speech, music or releases.

## Files and decisions

- private casting sheet is a private local contact sheet. It embeds small previews. private source manifest links to originals. A134, A182 and A262 are the owner-confirmed Will, Nicole and Oscar anchors. Other photos are leads for review. Mae, June, Grant and Tess are fictional cast proposals. Verify consent, age, role uniqueness and all secondary images before use.
- The visual research used the two YouTube descriptions and storyboard previews, the director interview, shared-album previews and the supplied guide. The opening studio transcription is provisional. Verify the text in Titles.ass against the owner's master. The linked voice videos were identified by their share metadata. Isolated usable speech has not been verified. The cast links are private references, never valid as generation API media URLs.
- Screenplay.md is the readable script. Queue.json is the editable prompt list and source for Run.py. Edit.csv uses zero-based inclusive starts and exclusive outs. Dialogue-guide.srt uses estimated speech timing. Update these together when changing a scene.
- Chateau.blend is a Blender 5.3.1 blocking model of the principal hall and dining room, with five cameras, 120 markers, twelve initial settings and simple scale stand-ins. Camera 01 is the opening view when the file loads. It contains no real face meshes. The other sets have written specifications. Blender_stage.py recreates the initial stage in a fresh process and replaces the scene. Save any revised model separately first.
- Elements.json lists 38 named bindings. Create approved views, wardrobe sheets, locations and props. In MCP select the actual resolved assets. Use the exact visible cast in each row. For Q083 use the actual isolated spoken memo from Q080, never a second synthetic reading.
- The .ass files add the studio and movie titles, selected date cards and credits via FFmpeg with libass. Update actual billing and disclosure if the production changes. Q119 is local art. Oscar's Q120 is a normal video job. The automatic cut has no music and uses generated production sound. The editorial pass handles voice and picture repairs, additional foley, sound bridges, color matching, mix and caption sync.

## Route A  /  Claude and Higgsfield MCP

Connect https://mcp.higgsfield.ai/mcp using the authorized account. Check the exact model, Draft mode, 480p, 16:9, duration, audio, reference formats, region, real-person restrictions and balance. Verify both lead voices with test lines. Use the guide's Soul ID → outfit sheet → Element → resolved shot references workflow. Settle the approval and spending limit before uploads or paid calls. Use Queue.json to stage the four pilot jobs. Record each acceptance in Shot-Log.csv as described in START-HERE.md before the remaining 115. Save each accepted take in takes/Q001.mp4 through takes/Q120.mp4 except Q119. Preserve original outputs and service IDs separately. Provide MEMO80.wav in the project root. Use the local assembly commands below. Do not also submit the same shots with Route B.

## Route B  /  Optional paid API runner

This is a separate route using the [Higgsfield API](https://open.higgsfield.ai/models/bytedance/seedance-2.5/reference-to-video/api-reference). It does not use subscription credits through MCP. Verify live terms, capabilities and price. At the documentation snapshot of $0.1177 per output second for image and audio input, one 60-second pilot would be about $7.06 and the full 1,785 generated seconds including that pilot about $210.09. These are illustrative API estimates before any training, still generation, voices, taxes, alternate takes or other services. Do not use them as a current quote.

Use Python 3.10+ with FFmpeg and ffprobe on PATH and the Georgia and Arial fonts or checked substitutes. Run commands from the extracted folder.

1. Run `python Run.py check`. This is offline. Copy Bindings.example.json to Bindings.json and fill only with approved, direct HTTPS image and voice asset URLs accessible to the provider for the duration of the job. Use private, expiring links. Do not paste Google share pages. Do not share your completed bindings. Review Q001, Q012, Q048 and Q120 mappings carefully. The optional API route sends the images and audio specified for each job, one reference per binding. No video inputs.
2. Set verified_rate_usd_per_second and usd_ceiling to the verified rate and approved cumulative API generation budget. The ceiling is a local estimate using that rate, not a provider-enforced cap. Use a provider limit where available. Run `python Run.py plan`, then `python Run.py plan --batch all`. Neither sends requests.
3. After valid permission, consent, account and model checks, set approved and region_and_model_verified to true. Supply HF_KEY through your secure process environment. Never write secrets into these files. The next two commands incur charges. Run the pilot first with `python Run.py run --authorize-paid`. Inspect all results. Check reference interpretation and exact dialogue. After recording all four pilot acceptances as described in START-HERE.md and within the authorized limit run `python Run.py run --batch all --authorize-paid`. The runner polls serially and resumes known jobs. It does not finalize, train identities or automatically pay for a retake.
4. Ledger.json tracks request IDs and reserves estimated costs before POST. If a submission stops with pending-reconcile and no ID, compare it with the provider job history. Fill the confirmed request_id on the existing record. Only clear a reservation if the provider confirms no request was created. Resolve a rejected take by saving the approved replacement in takes under its original name and recording the new job and cost separately. Never run two copies concurrently. Remove a stale run.lock only after verifying the previous process ended. Do not reuse a stale ledger for another project.

## Assembly

- `python Run.py cards` renders the 15-second paper credit clip to edit/Q119.mkv for review.
- Place a clean 1–13 second mono spoken memo from Q080 in MEMO80.wav. Trim leading silence. Q083 needs a quiet room bed without speech. If Q080 is mixed, obtain the isolated voice recording or use an authorized dialogue separation tool and listen for bleed.
- `python Run.py assemble` checks the 119 takes for 480p, roughly 16:9, audio and approximately 15 seconds. It conforms to 360 frames per take, adds cards, places the filtered memo and verifies the 43,200-frame MP4. It recreates edit/ intermediates and creates Christmas-0830-Draft.mp4. Archive any earlier draft before rerunning. Never store source work in edit/.
- Listen and watch the entire output in real time. Adjust individual takes for lip sync, edit points, pacing, hands, likeness and paw contact. Extend room tone and match the mix across cuts in the finishing session. Measure loudness and true peak after export. Correct the supplied subtitle guide to actual performance and verify title spelling. Keep the private project separate from a distributable cut.

## Local verification

Blender reopened and rendered the stage. The offline assembly test used a 15-second stand-in with silence, reused matching normalized footage for repeated plain slots and processed the distinct title, memo, tag and credit slots. Both tracks measured 1,800 seconds, with 43,200 picture frames. The live paid API, account region, media permissions, voice suitability, actual scene continuity and finished mix remain unverified.
