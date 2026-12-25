<!-- You read the source. You'll fit right in here. Have a look at the commit hashes too. -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="header-dark.svg">
  <img src="header-light.svg" width="720" alt="A diff. Removed: make the jump feel fair. Added: add 100 ms of coyote time at the ledge. The words coyote time are highlighted. Nobody stands beside the line that works.">
</picture>

# We debug sentences.

Our GPT, Code Copilot, had [10M+ conversations](https://promptspellsmith.com/about#code-copilot). The people who got great answers weren't better programmers. They used more precise words. "Make it faster" got a lecture. "The list re-renders on every keystroke" got a fix.

So we treat prompts like code. They have versions and tests. They have bugs, and when two agents make the same mistake, the bug is in our sentence.

```
$ npx github:PromptSpellSmith/words the hit has no weight

Hitstop  /HIT-stop/  Game design
Freezing the action for a few frames when a hit lands, so it feels heavy.

Say: Add 60 ms of hitstop when the hammer connects. Freeze both characters, keep the
dust moving, then let the knockback go.
Not screen shake: Shake moves the camera. Hitstop holds time still.
```

## Bugs we found in our own prompts

| We wrote | What the agents did | The fix |
|---|---|---|
| "Everything I'm not pointing at fades back." | [Both faded the whole room](https://github.com/PromptSpellSmith/recast/tree/main/recasts/shelf-that-opens) | "The cabinet, the blocks and the rest of the page stay exactly as they are." |
| "Place the trees on a jittered grid." | [Three agents, working alone, planted the same crowded wood, tree for tree](https://github.com/PromptSpellSmith/receipts/tree/main/name-the-fix) | "They should be spread out evenly, but it should still look like a real wood, not an orchard." Opus got it. Haiku needed "No two trees should overlap" as well |
| "Blow everyone away with the beauty." | [A moon, a lighthouse, a flying fish, and two bicycle chains running backwards](https://github.com/PromptSpellSmith/receipts/tree/main/pelican) | "Also use lifelike lighting and shadows." |
| "Use phone-wire AA." | [A rougher fix, with 1.8 times the error](https://github.com/PromptSpellSmith/receipts/tree/main/phone-wire) | Delete the sentence |

## Look under the hood

**[receipts](https://github.com/PromptSpellSmith/receipts)** is the evidence for the last three rows, and the first is in recast. 124 agents, the rules we wrote first, the prompts as sent and the file each agent left. CI scores all 124 again and fails if a number moves.

**[words](https://github.com/PromptSpellSmith/words)** is a dictionary that works backwards. Say what's wrong in plain words and get the term, with a prompt that puts it to work. No model, no network, no dependencies.

**[recast](https://github.com/PromptSpellSmith/recast)** is an agent skill. Show it an interaction you love, and it films it, measures it and writes the prompt that builds the idea again in your own drawing.

We keep a dictionary of craft terms, and our own tests say that naming the technique can make things worse. Both are here. Come and argue.

## House rules

1. **Guess first.** We write down what we expect before the first run, and the wrong guesses stay in.
2. **One prompt, fresh agents, no second message.** If it needs a second message, the prompt isn't finished.
3. **The maker comes first.** Their name and their own post, before anything of ours.
4. **Every run stays,** the ugly ones too.

## Hang around

- **[Add a word](https://github.com/PromptSpellSmith/words#add-a-word).** One small file. Kitchens, stages, workshops and the sea are wide open.
- **[Bring a model](https://github.com/PromptSpellSmith/receipts#bring-a-model).** One command puts your agent through our tests, and CI scores what it left again.
- **[Prove us wrong](https://github.com/PromptSpellSmith/receipts/issues/new/choose).** An issue with a number in it goes to the top.

The library lives at **[promptspellsmith.com](https://promptspellsmith.com)**. Agents can start at [llms.txt](https://promptspellsmith.com/llms.txt).
