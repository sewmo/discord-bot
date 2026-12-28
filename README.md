# discord-bot

A first Discord bot, in Python with discord.py.

**Created:** December 2026  
**Last changed:** December 2026

## About

An unfinished bot for learning how discord.py handles events and commands.

| Trigger | Response |
|---|---|
| A message starting with `hello` | Replies with "Hello!" |
| Someone joins the server | Sends them a welcome message |
| `!hello` | Greets the user. Doesn't work yet |
| `/add-task` | Placeholder that only confirms. Doesn't show up yet |

## Tools and libraries

- Python 3
- [discord.py](https://discordpy.readthedocs.io)
- [python-dotenv](https://pypi.org/project/python-dotenv/)

## Setup

1. Create a bot in the [Discord developer portal](https://discord.com/developers/applications). Turn on the "Server Members" and "Message Content" intents.
2. Install the packages:

   ```
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and add the bot's token. Never share or commit this file.

## Usage

```
$ python bot.py
```

The bot writes a detailed log to `discord.log`. It contains server and user names, so it isn't committed either.

## To do

- Save tasks with `/add-task`.

## Known bugs

- `!hello` never runs, because `on_message` doesn't pass messages on with `bot.process_commands`.
- `/add-task` isn't registered with Discord, because the command tree is never synced.

## License

MIT, see [LICENSE](LICENSE).

Code by [sewmo](https://github.com/sewmo). Claude wrote this README and set up the repository.
