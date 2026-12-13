# ChatGPT Image Delivery Protocol — V5

This protocol applies **only when the user explicitly asks to see, show, preview, display, or compare an image**. Rendering, quality inspection, completion, or a final report does not authorise image display.

## Before delivery
1. Identify the exact project slug, revision and output path from the completed job/status or asset catalogue.
2. Confirm the requested output type (single preview, frame, spritesheet, GIF or comparison set).
3. Fetch only the requested output bytes. Do not display unrelated or intermediate revisions unless requested.

## Route A — direct MCP image content
When a connected engine tool returns actual image content, forward that exact part using the host image helper (for example, image(part) inside functions.exec). Confirm the tool output contains an image item.

## Route B — GitHub Base64 fallback
1. Fetch the exact file using GitHub fetch_file with encoding: "base64".
2. Remove all whitespace from the returned Base64 payload.
3. In functions.exec, emit the actual bytes:

~~~js
const cleanBase64 = fetchedFile.result.content.replace(/\\s+/g, "");
image("data:image/png;base64," + cleanBase64);
~~~

For GIF, use data:image/gif;base64,.

4. Confirm the tool result contains an actual image item and that it matches the requested asset/revision.
5. If no image item appears, retry once with a fresh fetch. If the user still cannot see it, treat delivery as failed and provide the exact GitHub file link as fallback.

## Display boundaries
- Never display images automatically at job completion or at the end of a batch.
- Never attach every revision by default.
- If the user asks for one image, show only that image.
- If the user asks for all revisions or a comparison, show only the requested set.
- Internal image inspection for quality control is allowed and expected; it does not imply permission to display.
- Do not print Base64 into chat, use empty image queries, invent sandbox paths, or claim an attachment/preview that was not actually emitted.

## Three independent success checks
- **Render success:** the phone rendered and locally decoded the output.
- **Repository verification:** the runner read uploaded bytes back and verified SHA-256 before marking completion.
- **Conversation delivery:** only relevant when requested; an actual image item was emitted and the user confirms it is visible.

A completed job or verified GitHub upload does not prove visible image delivery.
