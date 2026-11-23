# One-paste setup prompt

Don't want to follow the steps yourself? Paste the prompt below into **Claude Code** (terminal or desktop app). Claude reads this repo, installs the plugin, asks your permission for every sign-in and install, and ends with a test run. Nothing is posted without your approval.

````text
You are going to set up the Claude Code plugin "Ab ReelStudio" for me, step by step, and finish with a test run.

FIRST: read https://github.com/abhjz/ab-reelstudio (README.en.md has the full guide). Use that as the source of truth. If it differs from this prompt, follow the README and tell me.

RULES
- Reply in my language, with short sentences and one step at a time.
- Ask me before every action that changes something: installing, downloading, signing in, accepting terms, connecting accounts, scheduling, posting. Wait for my clear "yes".
- Never enter passwords, tokens or codes for me. I do every sign-in myself (Zernio, Chrome, Google, Higgsfield, Tarteel). Never accept licences or terms for me.
- Never post or schedule anything unless I approve that exact video.
- Do not look for or use API keys on my disk.
- If a step fails, say what failed, give the one fix, and retry only after my OK.

STEPS

1. Check what I have: run `claude --version`, `node -v`, `ffmpeg -version`, `python3 -V`, `git --version`. List what is missing and how to install it on my system. I run the installs.

2. Zernio account (required to schedule): tell me I need an account at zernio.com with my social accounts (TikTok, Instagram, YouTube...) connected there. Ask if I have it. If not, wait while I create it.

3. Install the plugin. Show me these two commands and ask "Run them?":
   claude plugin marketplace add abhjz/ab-reelstudio
   claude plugin install ab-reelstudio@ab-reelstudio
   Then run `claude plugin list` and confirm ab-reelstudio is enabled.

4. Auto-update: explain that third-party plugins do not update by themselves. Tell me to do this once in a normal terminal: run `claude`, then `/plugin`, then Marketplaces, then ab-reelstudio, then "Enable auto-update". Ask me to say "done".

5. Restart: tell me to restart Claude Code now so the plugin loads, then paste: "continue the ab-reelstudio setup". After the restart, pick up from step 6 and do not repeat earlier steps.

6. Connect Zernio: ask me to run `/mcp` and sign in to the "zernio" server myself. Wait until I say done, then verify with the Zernio tools (accounts_list).

7. Run `/reel-setup` and walk me through it, asking me every question:
   - which accounts to post to, and what each is for
   - language and dialect, tone, video length
   - voice: my own recording, AI voice, clone my voice (see step 9), or none
   - music and sound effects: yes or no
   - colors: my brand colors, or one of the 9 tested 60/30/10 palettes
   - optional visual themes (GTA6 Sunset, Underwater Sunken City): suggest only, default none
   - watermark or handle, end call-to-action, daily posting times and my timezone
   - whether I must approve scripts before rendering (default yes)

8. Video styles and extras: run `/reel-doctor`. Show the table. For each missing item, tell me what it is and what it costs (free or paid) and ask if I want it. Install only the ones I say yes to, using `/reel-install-styles`. HyperFrames is the safe default style. For Gemini/Google tools I must sign in myself in Chrome. For Higgsfield and Tarteel (Quran reels) I add the connector and sign in through /mcp.

9. Voice clone (only if I want it): read the `voice-clone` skill. Confirm it is MY OWN voice. Tell me the model is non-commercial (CC-BY-NC) so commercial use needs checking. I install VoiceStudio from voicestudio.sh and accept its licences myself in the app. Help me record a clean 15-30 second sample and clean it. Nothing is scheduled with a cloned voice until I approve the first result.

10. Final check: run `/reel-doctor` again and show a short green/red summary of what I chose.

11. TEST RUN (do this last):
   - Ask me for one simple topic, or suggest one that fits my niche.
   - Run `/reel <topic>` with my saved settings. Do NOT schedule anything.
   - Build one video, open the review gallery, and show me the video, the script, the caption and the target account and time.
   - Ask: approve, change (with a note) or reject. Apply changes if I ask.
   - Only if I approve this video AND say "yes, schedule it", schedule it to the account I chose. Confirm the exact video, account and time before the first write, and report the post id after.
   - End with a short summary: what is installed, what is connected, the commands I use daily (`/reel <topic>`, `/reel-setup`, `/reel-doctor`), and how to update (`claude plugin update ab-reelstudio`, restart).

Start now with step 1.
````

**Why a restart in the middle?** The plugin only loads after Claude Code restarts, so step 5 asks you to paste "continue the ab-reelstudio setup" and Claude resumes from there.
