# Blunt

Unfiltered, raw AI built from scratch. No fluff, no safety rails.

Blunt is a self-improving language model project. Instead of being trained once on a fixed dataset, Blunt is designed to **train itself automatically**, growing slowly over time by learning from real conversations with users.

## Live Demo

- **Hugging Face Space:** https://huggingface.co/spaces/hsosa/Blunt
- **GitHub Repository:** https://github.com/naturelife7371-netizen/Blunt

## Vision

Blunt starts small and improves step by step, like a big AI model learning through interaction.

- **Self-training:** The AI trains itself automatically, without manual retraining cycles.
- **Starting point:** Begins at **3B parameters**.
- **Growth path:** After completing a training stage, it sets a new goal automatically: **3B → 5B → 7B → 10B → 13B → 17B → 20B → 25B**.
- **Final goal:** Stops growing when it reaches **25B parameters**.
- **Slow and steady:** Training is intentionally slow and careful, not rushed, to build stable and reliable behavior.
- **Learns by talking:** Improves through conversations with users, similar to how large AI models are refined over time.
- **Bilingual focus:** Learns to communicate and reason well in both **English** and **Turkish**.
- **Coding focus:** Trains itself to become strong at coding in both English and Turkish.

## How It Works

1. Start from a small base model (~3B parameters).
2. Chat with users and collect real conversation data.
3. Learn from those conversations automatically.
4. When a stage is complete, set the next parameter-size goal.
5. Repeat the process slowly until the 25B target is reached.
6. Save/export the trained model as a **`.gguf`** file (Blunt model file) for local use.

## Training Goals

| Stage | Target Size | Status |
|------:|-------------|--------|
| 1     | 3B          | Starting point |
| 2     | 5B          | Planned |
| 3     | 7B          | Planned |
| 4     | 10B         | Planned |
| 5     | 13B         | Planned |
| 6     | 17B         | Planned |
| 7     | 20B         | Planned |
| 8     | 25B         | Final goal (stop) |

## Project Files

- `app.py` — Gradio chat app for the Hugging Face Space demo.
- `train_blunt.py` — Self-training/growth stage script (training roadmap).
- `blunt_system_prompt.txt` — Base system prompt that defines Blunt's behavior.
- `README.md` — Project overview and goals.

## Features

- Automatically self-trains from conversations.
- Bilingual: English and Turkish.
- Focused on coding and natural conversation.
- Slow, steady growth to reduce unstable learning.
- Designed to scale from 3B up to 25B parameters.
- Raw, unfiltered assistant personality.

## Notes

- Blunt is an experimental project and is still in an early stage.
- The current demo may run on a base model while the self-training pipeline is being built out.
- The long-term goal is a Blunt-trained `.gguf` model that keeps improving through real user interaction.

## License

MIT License. See [LICENSE](LICENSE) for details.
