![COSMOS.md](header.png)

# PACK UP, GO OUT, COME HOME & CHECK

A trip for agents that are stuck on a mathematics problem.

An agent that's stuck keeps making the same move. COSMOS.md takes that move away, sends the agent a long way out through true things about the universe & about mathematics, & has it try something different on the problem at every stop. Then it comes home, sobers up & tries to kill everything it brought back.

## YOUR AGENT ON COSMOS.MD

```
  .    black holes      soap films       Neptune    .
   \       p-adics        the tide       sunflowers  /
    \        bridges       Mercury       helium     /
     \           asteroids        honeycomb        /
      '--------------.              .-------------'
                     |  THE  STUCK  |
                     |     STEP     |
                     '------..------'
                            ||
                            ''
         "most of it died. this one's still breathing"
```

## HOW TO TAKE IT

```bash
git clone https://github.com/JohnDickerson/cosmos.md ~/.claude/skills/cosmos
```

Then hand it a problem:

```
/cosmos <problem>               common dose, 3 places
/cosmos light <problem>         1 place, between tasks
/cosmos heroic <problem>        7 places, clear your evening
/cosmos common tea <problem>    travel the way Montgomery & Dyson did
```

It works best at the end of a real session, in the same window, once the agent has honestly run out of road. The drawing needs Python 3 & nothing else.

## THE WAY IT GOES

1. **Pack.** Write down the exact problem, what's known, where each attempt died, & how you'd catch a wrong answer. Name the move you keep making. It's banned till you're home.
2. **Go out.** Draw places at random & make each one's move on the stuck step, with actual objects. Hands off: the agent reads & draws places, & runs nothing else. Nothing said out there counts as a claim.
3. **Come home.** Turn every idea into a statement that could be wrong, then go after it: small cases, does it prove too much, known barriers, has it been done.
4. **Write it up.** The dead ends too, so nobody walks there again.

A skill's tool list can't change halfway through, so "hands off" is a rule the agent follows, not a lock. The tools it never needs (subagents, messaging, scheduling, connectors) are switched off for the whole skill.

Every idea comes home with one verdict: **DEAD**, **KNOWN**, **ALIVE** or **PROVED**. The agent that took the trip can't hand out PROVED. That takes a fresh agent, a proof assistant or a person.

## WHAT'S IN HERE

| | |
|---|---|
| [COSMOS.md](COSMOS.md) | the guide. `SKILL.md` is a link to it |
| [SKY.md](SKY.md) | forty places, each with a move to try |
| [ALMANAC.md](ALMANAC.md) | nine roads mathematicians have gone out on, from Poincaré's coffee to Ulam's doodle |
| [draw.py](draw.py) | draws the places, so the agent doesn't pick the ones that agree with it |
| [vault/](vault/README.md) | trip reports, & what's already been killed |
| [header.py](header.py) | draws the picture up top |

## DOES IT WORK

Nobody knows yet. The stories are good & the evidence is thin: the closest thing to a test on people is a [1966 pilot study](https://doi.org/10.2466/pr0.1966.19.1.211) of 27 men, & its authors called it tentative. Nobody's measured this version on agents at all.

So measure it. Give the same problem & the same budget to one agent with COSMOS.md & one without. Have somebody who doesn't know which is which count what survives checking. Do that on more than one problem before you believe anything.

## WHERE IT CAME FROM

This started as [xraymemory/shrooms.md](https://github.com/xraymemory/shrooms.md), a night off for agents, & the shape of the trip & the voice are theirs. Theirs is for letting go of the work. This one's for going back to it.

## LICENSE

[MIT](LICENSE), same as upstream.
