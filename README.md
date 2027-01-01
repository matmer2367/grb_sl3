<div align="center">

<img src="assets/logo.png" alt="GBR SL3 logo" width="160">

```
 ██████╗ ██████╗ ██████╗       ███████╗██╗     ██████╗
██╔════╝ ██╔══██╗██╔══██╗      ██╔════╝██║     ╚════██╗
██║  ███╗██████╔╝██████╔╝█████╗███████╗██║      █████╔╝
██║   ██║██╔══██╗██╔══██╗╚════╝╚════██║██║      ╚═══██╗
╚██████╔╝██████╔╝██║  ██║      ███████║███████╗██████╔╝
 ╚═════╝ ╚═════╝ ╚═╝  ╚═╝      ╚══════╝╚══════╝╚═════╝
```

### **Your Breakpoint run has rules now.**
*A console companion for Ghost Recon Breakpoint that turns every mission into a roguelike run.*

`Python 3` · `runs in any terminal` · `your save stays on your machine`

</div>

---

## Stop playing Breakpoint. Start *surviving* it.

You know the loop: kill, loot, repeat, with no stakes. **GBR SL3** changes that.
Keep this companion open next to the game and report what you did. It scores you
and unlocks things you've earned. It also takes things away when you play dirty.

It never touches the game. It's a referee, a quartermaster and a storyteller
in one terminal window.

## What's inside

**A score that judges how you play**
Assault, Technology, Medic, Construction, Brutality, Liberation, Mercyless Killer:
every action feeds a different score. Headshot specialist, field medic or
scorched-earth brute? It notices, and your rules follow.

**Rules that change with you**
Unlocks aren't permanent. Conditions are checked after every report, so you
have to *keep* earning your privileges. Play clean and doors open. Go too far
and they close. Your **Liberation** resets each report, while your **Brutality** stays with you.

**A living world**
The world level isn't a setting, it's a reaction. It moves with your score
and has hysteresis, so it doesn't flicker back and forth. Climb high enough
and the island starts to fight back.

**Market, loadout, confiscation**
Sell your haul, register the weapons you're allowed to carry and store the
rest. Confiscate enemy gear, but remember that *who* takes it matters. A
beginner who takes from the enemy is a liberator. A veteran doing the same
is a looter.

**A living economy: firms, stocks, your own business**
Firms rise, get bought out, embargoed or founded while you play. Trade shares
on the Stocks page (giants hold only a minority stake, dividends are paid in BR),
check the market legend to see who buys what, and found or own firms yourself.
Your firms eat BR, and you decide who feeds them. Price charts only start when
a firm exists, and overseas firms are tagged **OVERSEAS** in the Stocks status
column (Skell's reach is short out there).

**Outposts, jobs, squads, teammates**
Register outposts, take jobs with requirements, assemble a squad, and
deal with what happens when someone doesn't come back. Any glasses unlock also sets the mission reminder to dynamic. Play peaceful and the
squads recruit you, with a permanent *join the squads* menu entry. Under Skell's
shadow you can even work as a spy.

**Death means something**
Lose your operator and the consequences are real: weapons, score, a
revive price. Nothing is free.

**Story mode: the rebels**
A personal-level story told in film-style scenes, with cold opens and a title
card. Two playable characters share one world and you can switch between
them. The story never forces your hand. The choices stay yours.

## Quick start

```bash
pip install pyyaml
py main.py
```

Or on Windows, double-click **`gbr_sl_3.bat`**. It opens its own console window.

Add the argument `deb` for debug mode.

> Tip: use a wide terminal. The app adapts its layout to the window width,
> and an empty Enter refreshes the page.
>
> Tip for big screens: play Breakpoint in **windowed mode** and put this console
> right next to the game. That way you can keep an eye on both without alt-tabbing.

## Good to know

- Your save (`save_data.yml`) is created locally and is **not** part of this repo.
- To add a page, drop a file into `pages/page_data/` and register it in `pages/__init__.py`.
- Game data (weapons, items, teammates, unlock conditions) lives in `gamedata/`.

## Disclaimer

Fan-made companion tool. Not affiliated with or endorsed by Ubisoft. *Ghost Recon*
and *Breakpoint* belong to their respective owners. The story and
factions are our own and stay at personal level.

<div align="center">

**Ready, operator?**

`py main.py`

</div>

## Downloads

- **Latest (stable):** [v1.2.0](https://github.com/matmer2367/grb_sl3/releases/tag/v1.2.0), with squads, spy jobs, peaceful path and firms/stocks (Windows EXE included, no Python needed)
- Older versions: [all releases](https://github.com/matmer2367/grb_sl3/releases)
