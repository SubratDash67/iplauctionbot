# Discord IPL Auction Bot - Setup Guide

## Step 1: Create Discord Bot

1. Go to https://discord.com/developers/applications
2. Click "New Application" > Name it > Create
3. Go to "Bot" in left menu > "Add Bot"
4. Click "Reset Token" > Copy and save the token
5. Enable these under "Privileged Gateway Intents":
   - MESSAGE CONTENT INTENT
   - SERVER MEMBERS INTENT
6. Go to "OAuth2" > "URL Generator"
7. Check: `bot` and `applications.commands`
8. Check permissions: `Administrator`
9. Copy the generated URL > Open in browser > Select your server > Authorize

## Step 2: Install Requirements

```bash
pip install -r requirements.txt
```

## Step 3: Add Bot Token

Create `.env` file in the bot folder:
```
DISCORD_TOKEN=your_token_here
```

## Step 4: Run the Bot

```
python Bot.py
```

Wait for:
```
Syncing slash commands globally...
Slash commands synced!
Logged in as BotName (ID: xxx)
Bot is ready! Use /userhelp or /adminhelp to see all commands.
```

Slash commands take 1-2 minutes to appear in Discord after first run.

---

## Commands

Admin commands work in every channel. User commands are limited to the channels below (once channels are configured with `/setauctionroom`, `/setauctionchat`, `/setauctionteam`, `/setnotifyauction`). See `slash commands.txt` for the full list.

### #auction-room (bidding)
| Command | Description |
|---------|-------------|
| `/bid` | Place a bid (auto-detects your team) |
| `/bidhistory [limit]` | Show recent bid history |
| `/teambids TEAM` | Show bid history for a team |
| `/start` `/stop` `/pause` `/resume` | Auction control (Admin) |
| `/skip` `/skipset` | Skip current player / set (Admin) |
| `/soldto TEAM` | Manually finalize sale, 15s cooldown (Admin) |
| `/unsold` | Mark player unsold (Admin) |
| `/undobid` `/rollback` | Undo last bid / last sale (Admin) |
| `/reauction` `/reauctionall` `/reauctionlist` `/reauctionmultiple` | Bring unsold players back (Admin) |
| `/addplayer` `/addplayers` `/removeplayers` | Edit lists (Admin) |
| `/loadcsv` `/loadsets` `/loadretained` | Load players / sets / retained players (Admin) |
| `/moveplayer` `/moveplayers` | Move players between sets (Admin) |
| `/setcountdowngap` `/setplayergap` `/unsoldtime` `/changebaseprice` | Timing and price settings (Admin) |
| `/clear` | Clear auction data but keep retained data (Admin) |

### #auction-chat (discussion, no bidding)
| Command | Description |
|---------|-------------|
| `/myteam` | Check your team |
| `/squad TEAM` | View a team's squad and purse |
| `/showteams` | Show all user-team assignments |
| `/showlists` | Show all lists |
| `/showpurse` | Show team purses |
| `/status` | Show auction status |
| `/allsquads` | Summary of all squads |
| `/findplayer` | Find a player across lists, squads and sales |
| `/userhelp` | Show user commands |
| `/assignteam` `/assignteams` `/unassignteam` | Team assignment (Admin) |
| `/setpurse` `/resetpurses` | Purse management (Admin) |
| `/trade` `/swap` | Trades and swaps (Admin) |
| `/addtosquad` `/release` `/releasemultiple` `/fixduplicates` | Squad management (Admin) |
| `/setlistorder` | Set auction order of lists (Admin) |

### #auction-notify (announcements and logs)
| Command | Description |
|---------|-------------|
| `/tradelog` | Show all trades |
| `/showunsold` `/showskipped` | Show unsold / skipped players |
| `/announce` `/settradechannel` `/setstatschannel` `/adminhelp` | Admin tools |

### #auction-team
| Command | Description |
|---------|-------------|
| `/teamsquad` | Show players in your team |

---

## Quick Start

**Teams:** MI, CSK, RCB, KKR, SRH, RR, DC, PBKS, GT, LSG  
**Salary cap:** 130 Crore per team. Each team's remaining purse (after retained players and any retention deduction) is set in `config.py` (`TEAMS`) from the official IPL 2027 retained player list.

**Data files:**
- `retained_players.py` - IPL 2027 retained players per team
- `Auction_list.xlsx` - IPL 2027 auction list (282 players, 39 sets; overseas players marked with a plane emoji; base price in Lakhs)

---

## How to Run Auction

**Setup (One-time):**
```
/assignteam @user TEAM    # Assign each user to a team
/loadretained             # Load retained players into squads
/loadsets                 # Load the next sets from Auction_list.xlsx
/showpurse                # Verify purses (adjusted for retained players)
```

**Optional - Release Retained Players:**
```
/release MI "Rohit Sharma"    # Release player back to auction
/squad MI                     # View current squad
```

**Start Auction:**
```
/start
```

**During Auction:**
- Player announced -> Users `/bid` to place bids
- **Timers** (set in `config.py`, some adjustable with admin commands):
  - No bid in 60s -> Player goes UNSOLD
  - After a bid, 15s with no new bid -> SOLD to highest bidder (Going Once / Twice / Thrice warnings)
  - 5s gap between players
- **Admin Controls:**
  - `/soldto TEAM` - Manually sell (15s cooldown after last bid)
  - `/unsold` - Mark unsold and skip
  - `/undobid` - Undo the last bid
  - `/rollback` - Undo last sale if mistake

**View Results:**
```
/teamsquad          # Your team's players
/bidhistory 20      # Recent 20 bids
/showpurse          # Remaining purses
```

**Data Saved:**
- `auction_data.xlsx` - Results, team summary, unsold, trade history, squads
- `auction.db` - Complete database with audit trail

---

## Troubleshooting

**Commands not showing:**
- Wait 1-2 minutes after first run
- Restart Discord client

**Bot not responding:**
- Check token in `.env` file
- Verify Message Content Intent is enabled
- Check console for errors

**Auction frozen after restart:**
- Bot auto-resets to inactive for safety
- Use `/start` to begin new auction

**Cannot use /soldto:**
- 15s cooldown after last bid (shown in error)
- Use `/unsold` to skip player without cooldown

