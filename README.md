# ClaudePlatform-101

A minimal TypeScript example that sends one message to Claude through the [Anthropic TypeScript SDK](https://github.com/anthropics/anthropic-sdk-typescript) and prints the response.

## Prerequisites

- **Node.js 20.6 or later** (needed for the `--env-file` flag). Check with `node -v`.
- **An Anthropic API key** from the [Claude Console](https://console.anthropic.com/).

## Setup

1. **Install dependencies**

   ```bash
   npm install
   ```

   This installs:
   - `@anthropic-ai/sdk`: the official client library used in `api-call.ts`
   - `tsx`: runs TypeScript files directly, with no separate compile step
   - `typescript` and `@types/node`: type checking and Node type definitions

2. **Add your API key**

   Create a file named `.env.local` in the project root:

   ```
   ANTHROPIC_API_KEY=your-key-here
   ```

   `new Anthropic()` reads `ANTHROPIC_API_KEY` from the environment automatically. `.env.local` is listed in `.gitignore`, so your key is never committed.

## Run

```bash
node --env-file=.env.local --import tsx api-call.ts
```

What the command does:

| Part | Purpose |
| --- | --- |
| `--env-file=.env.local` | Loads the variables in `.env.local` into the environment (built into Node 20.6+) |
| `--import tsx` | Registers `tsx` so Node can run `.ts` files |
| `api-call.ts` | The script to run |

To shorten this to `npm start`, add a script once:

```bash
npm pkg set scripts.start="node --env-file=.env.local --import tsx api-call.ts"
```

## How the code works

```ts
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();          // picks up ANTHROPIC_API_KEY

const msg = await client.messages.create({
  model: "claude-sonnet-5-5",            // which Claude model to use
  max_tokens: 2048,                      // upper limit on reply length
  messages: [{ role: "user", content: "Hello, Claude" }],
});

console.log("Claude's Reply:", msg);
```

- **Top-level `await`**: the script uses `await` outside a function. That only works in ES module mode, which is why `package.json` contains `"type": "module"`.
- **The response object**: `msg` contains the full API response (`id`, `model`, `stop_reason`, `usage` token counts, and `content`). To print only Claude's text:

  ```ts
  const block = msg.content[0];
  console.log(block.type === "text" ? block.text : block);
  ```

## Troubleshooting

| Error | Likely cause |
| --- | --- |
| `Could not resolve authentication method` / `401` | `ANTHROPIC_API_KEY` isn't set. Check `.env.local` and that you passed `--env-file`. |
| `404 not_found_error` mentioning the model | The model ID is wrong. Use a current ID such as `claude-sonnet-5-5`. |
| `Unknown file extension ".ts"` | You ran `node api-call.ts` without `--import tsx`. |
| `Top-level await is currently not supported` | `"type": "module"` is missing from `package.json`. |
| `Cannot find package '@anthropic-ai/sdk'` | Run `npm install`. |

## Cost

Each run makes one API call and is billed to your key. A short "Hello" exchange costs a fraction of a cent.
