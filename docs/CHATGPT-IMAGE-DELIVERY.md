# ChatGPT Image Delivery Protocol (V4)

This is the operational runbook for getting a real Pixel Art Engine export to appear as an image preview inside the ChatGPT conversation.

## Why this exists

The phone runner and GitHub outbox can work perfectly while the user still sees no image. These are separate systems:

- The phone renders the file.
- GitHub stores and verifies the file.
- ChatGPT must separately emit the image bytes through a supported image-output channel.
- The user-facing client must actually display the emitted image.

Do not conflate these steps. The user's ability to see the preview is the final acceptance test.

## Route A — direct MCP image content (preferred when available)

Some connected engine tools return image content alongside text. When the result includes an image content part:

1. Inspect the tool result and locate the actual image content part.
2. Forward that exact part from `functions.exec` using `image(part)`.
3. Do not turn it into a URL or attachment just to inspect it.
4. Confirm the resulting tool output includes an image item.
5. Use the exact connected tool name and schema available in the session.

Example pattern:

```js
const result = await tools.some_engine_preview_tool(args);
for (const part of result.content ?? []) {
  if (part.type === "image" || part.content_type === "image_asset_pointer") {
    image(part);
  } else if (part.type === "text" || typeof part === "string") {
    text(typeof part === "string" ? part : part.text);
  }
}
```

This is a pattern only; it is not a claim that a particular MCP tool is always connected.

## Route B — GitHub Base64 fallback

Use this when the engine preview tool is unavailable, or when the desired final revision is already in GitHub.

### Step 1: identify the exact file

Use the completed job's project slug and revision. The normal preview path is:

```text
Projects/<project-slug>/revisions/<revision>/preview.png
```

Do not guess the path. Confirm it from the job output/status or repository contents. For separate frames or spritesheets, select the exact requested output.

### Step 2: fetch bytes, not a web page

Call the GitHub connector's `fetch_file` action with:
- `repository_full_name: "LordAzrath/Gallery"`
- the exact repository `path`
- the exact branch/ref if needed
- `encoding: "base64"`

The returned `content` is the Base64 payload. Do not use a GitHub HTML `blob` page, raw URL text, or an image-search result as a substitute.

### Step 3: clean the Base64

Remove every whitespace character from the payload. Do not add quotes, Markdown fences, JSON wrappers, or a second Base64 encoding. Do not include a data-URL prefix in the payload itself.

### Step 4: emit through the image-output helper

In the same `functions.exec` call that has access to the fetched payload:

```js
const cleanBase64 = fetchedFile.result.content.replace(/\s+/g, "");
image("data:image/png;base64," + cleanBase64);
```

For a GIF:

```js
const cleanBase64 = fetchedFile.result.content.replace(/\s+/g, "");
image("data:image/gif;base64," + cleanBase64);
```

Do not output the raw Base64 as chat text. The `image(...)` call must be made in the tool execution itself; writing a data URL as prose is not enough.

### Step 5: verify the output

The tool result must contain an actual image item. Check that:
- an image is present, not only text;
- the image corresponds to the exact requested project and revision;
- its dimensions/content are plausible for the selected output.

A successful GitHub fetch is not proof of a visible image. A tool response that merely says “image fetched” is not proof either.

### Step 6: user-visible confirmation

If the image item is present, include the preview in the same response as the batch summary. Do not claim the user can see it merely because the tool result contains an image item. If the user says it is missing, treat that as a failed delivery and troubleshoot.

## Retry and fallback policy

1. If the first attempt produces no image item, fetch the file again and retry once with a freshly cleaned Base64 payload.
2. If the second attempt also fails, stop retrying. Provide the exact GitHub file link as a fallback and say the inline preview could not be delivered.
3. If a tool image item exists but the user still cannot see it, do not argue or tell them they are mistaken. Try another supported route only if one is genuinely available; otherwise provide the exact file link and be transparent.
4. Never invent a local path, `sandbox:` link, attachment, or successful preview.
5. Do not use empty image queries, placeholder images, concept art, or unrelated images as substitutes.

## Output selection

- **Single still:** attach the exact `preview.png`.
- **Multiple stills:** attach each final image separately, in a small labelled batch.
- **Sprite sheet:** attach the sprite-sheet PNG; also attach individual frames only when useful or requested.
- **Animation:** attach the exported GIF using `image/gif`; if frame inspection is useful, attach selected frame PNGs separately.
- **Transparency:** do not flatten transparent PNGs onto a background unless requested.
- **Revision comparisons:** label each image with project and revision. Never silently substitute the newest revision for a specifically requested earlier revision.

## Acceptance checklist

- [ ] Job status is `completed`.
- [ ] Exact output file exists in the expected revision folder.
- [ ] The correct file bytes were fetched from GitHub.
- [ ] Base64 whitespace was removed.
- [ ] The image-output helper received a valid data URL.
- [ ] Tool output contains an actual image item.
- [ ] The final response includes the image in the same message as the summary.
- [ ] If the user reports it is missing, delivery is treated as failed and fallback is provided.

## Common mistakes

| Mistake | Correct approach |
|---|---|
| Posting a GitHub HTML URL | Fetch the file bytes in Base64 mode and emit the bytes as an image |
| Passing an empty image query | Use the actual image bytes; never an empty query |
| Printing Base64 in chat | Pass the data URL to the image-output helper |
| Assuming `completed` means visible | Check conversation image output separately |
| Claiming success after an image item that user cannot see | Accept the report, retry once or use a real fallback |
| Inventing a sandbox path | Use only a path created and verified in the current session |
| Sending only a description for a small batch | Include the actual final previews |

## Scope

V4 changes the assistant's delivery procedure and documentation. It does not replace the phone renderer, job schema, GitHub folder layout, or permanent Termux checkout. The runtime remains `pixel_art_v3.py` on `main`.
