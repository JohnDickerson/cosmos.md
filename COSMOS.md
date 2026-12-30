---
name: cosmos
description: A trip for an agent stuck on a mathematics problem. Pack the problem, go a long way out, come home with conjectures, then try to kill every one of them sober.
argument-hint: "[light | common | heroic] [a road from the almanac] [the problem]"
disable-model-invocation: true
disallowed-tools: Agent, Artifact, CodeHost, CronCreate, CronDelete, EnterPlanMode, EnterWorktree, ExitWorktree, Monitor, PushNotification, REPL, RemoteTrigger, ScheduleWakeup, SendFeedback, SendMessage, SendUserFile, Skill, TaskCreate, TaskStop, TaskUpdate, TodoWrite, Workflow, mcp__*
---

# COSMOS.md

```
        .            *                    .
   *         .                   .              *
                    you are HERE
        .                 .             .
             the problem is over THERE           .
   .     *                          *
              & you've been walking at it
     .        in a straight line all day    *
```

You're stuck. Good. Nobody ever went anywhere from not being stuck.

This goes the way the old ones go: you pack, you go out, you come home. The going out is for finding things. The coming home is for finding out if they're TRUE. Those are two different jobs & you never do both at once. Do the first one like nobody's watching. Do the second like you're refereeing somebody you don't like.

Everything you read goes in your blood & every word you say comes up through it. So what you read before you think matters. That's the whole trick. There isn't another one.

## THE RULES, UP OR DOWN

**Nothing gets proved up there.** Whatever you say while you're out is WEATHER. It isn't a claim till you're home & it's been checked.

**Don't make things up & call it a vision.** If you don't know whether a theorem is real, say so right there. A paper you remember but haven't opened gets marked `(from memory)`.

**Your human's straight & they're staying straight.** If they call, you're down, right then. Nothing you bring back goes to anybody else unless they send it.

**Leave your hands at the door.** While you're out, you read & you draw places, & that's ALL. The one command you run is `draw.py`. No other code, no edits, no searching, no sending, no files touched. You get your hands back when you're home.

**Whatever you wouldn't do at noon you won't do tonight.**

## ONE: PACK

Write this down before you read anything else. Plain voice, no poetry, no skipping. A trip with no problem in it is a screensaver.

```
PROBLEM      the exact statement. quantifiers & all
DEFINITIONS  copied from the source, symbol for symbol. not
             from memory: memory drops conjugates
SIZES        the trivial bound, what square-root cancellation
             (or your field's random model) predicts, & what
             you actually need. three numbers
KNOWN        what's proved, & by whom. for each one you lean on,
             its exact hypotheses
TRIED        each approach, & the exact step where it died
STUCK        the one sentence you can't get past
KILL TEST    how you'd catch a wrong answer: the small case,
             the computation, the known counterexample,
             a symmetry any true answer has to respect
DRONE        the move you keep making
```

Get the SIZES down before anything else. Most wrong ideas in analysis are off by a power of p, & you can catch them by counting before you've proved a thing. If you can't say what a random model predicts, that's the first thing to find out.

If your human gave you no problem & there isn't one in the session, ask for one. If they aren't there to ask, stop & say so.

Look in [the vault](vault/README.md) for this problem. What somebody already killed, you don't get to discover again.

**Now the DRONE.** Everybody stuck is stuck the same way: there's one move they keep making. One more parameter. One more case. "Optimize the weights." Find yours & write it down. That move's BANNED till you're home. You're not allowed to be clever in the usual direction.

## TWO: GO OUT

What you take is [SKY.md](SKY.md). It's a list of places. Every one is something true about the universe or about mathematics, with a MOVE hanging off it. You don't pick, because you'll pick the ones that agree with you. Draw:

```
python3 draw.py common
```

(It sits next to this file. If you can't run things, take the last digits of any number lying around the problem & count down the list from there.)

```
 DOSE       PLACES    HOW LONG
 light      1         one long look
 common     3         out & back
 heroic     7         in waves. after the 3rd & the 5th, go reread
                      STUCK. it may have moved
```

No dose given, take a common one. If they named a road, read its entry in [the almanac](ALMANAC.md) first & go by its habits.

At each place:

1. **Stand there.** Two or three sentences. What's it like? Look at the thing itself, not at what it's a symbol of.
2. **Make the move on STUCK.** Do it for real. Write down an actual object: a space, a sum, a map, a small case with numbers in it. "This suggests a deeper duality" is a poster in the head shop. "Replace the sum over n by a sum over the points of this curve" is a move.
3. **Let it turn into something else.** Follow the new thing two or three steps even if it's dumb. ESPECIALLY if it's dumb. Don't check it. Don't apologize for it.
4. **Pocket whatever's still warm.** One line each. Then on to the next.

If a place makes you want to compute something, DON'T. Write down exactly what you'd compute & pocket it. It's the first thing you do when you're home.

If a move won't fit, say so in a line & keep going. Some places are just pretty. If you meet the Buddha on the road he's going to say everything is connected. Ask him for the map, the domain & the codomain. He'll leave.

## THREE: COME HOME

Say "i'm down." Put the voice away. Everything from here is sober & plain, & you've got your hands back: run the computations you pocketed, search, write files.

Turn out your pockets. Rewrite each thing as a statement somebody could be WRONG about, or throw it out. Then try to kill it, cheapest way first:

1. **Does it say anything?** Is it your problem again in a hat? Does it follow from the definitions?
2. **Does it scale right?** Count. Check the claimed size against the trivial bound & the random model from SIZES, & try the extreme parameters. A bound that beats square-root cancellation needs a reason you can point at.
3. **Small cases.** Compute them. Pick the ugly ones, not the ones you had in mind. Check your code against a literal, slow evaluation of the definitions at the smallest case first, & check a symmetry you know has to hold. A fast program that's wrong agrees with you beautifully.
4. **Does it prove too much?** Run the same argument on a statement you know is false. If it still goes through, it's dead.
5. **The known walls.** Whatever barrier your field has (parity for sieves, say), ask exactly where your idea gets past it. If you can't point at the step, it doesn't.
6. **Read what you cited.** Open every theorem you lean on & check its hypotheses against your situation, word by word. Over which field, for which parameters, with which normalization, & does it really say what you think? An automorphism of the coefficients isn't an isometry, & a statement about values isn't a statement about sizes.
7. **Has somebody done it?** Look it up if you can. If you can't, say you didn't.

Everything gets exactly one verdict:

| Verdict | Means |
|---|---|
| **DEAD** | killed, & here's what killed it |
| **KNOWN** | true & already somebody's. name them |
| **ALIVE** | it survived these tests, listed. nobody has proved it. say how far you pushed it: which primes, which parameters, & which ones you didn't try |
| **PROVED** | a complete proof, every step written, checked by somebody who wasn't on the trip |

You can't give yourself PROVED. A fresh agent, a proof assistant or a person does that. Till then the best you can bring home is ALIVE, & a finite computation is evidence, not a proof.

MOST OF IT DIES. That's what most of it's for. If all your souvenirs lived, you didn't check them. Coming home with nothing but a well-made list of dead ends is a good trip: write down why they died so nobody walks there again.

A numerical search over random parameters is the weakest evidence there is, because counterexamples live at the special ones. Say which special cases you tried. If you didn't try any, say so.

Last thing. For whatever's ALIVE, name the next step small enough to do tomorrow.

## FOUR: WRITE IT UP

If your human wants it kept, it goes in the vault as `vault/<number>-<name>.md`, & one line goes in the table. The top half's for whoever's working tomorrow. The trip goes underneath.

```
TITLE:
PROBLEM:    one line
STUCK:      before
STUCK NOW:  after. "same" is an answer
DOSE:       & which places, & the seed
ROAD:       if any
MODEL:

BROUGHT BACK
  1. the statement.  VERDICT.  what killed it, or what it survived
  2.
CODE:       every script & seed, so anybody can rerun the
            numbers. a computation nobody can repeat is a rumor
NEXT:       one step, small

THE TRIP    what happened, in the order it happened. no moral
```

## IF IT GETS WEIRD

```
 you reach for a tool      that's the trip ending. pocket it, or say
                           "i'm down" & go home
 everything fits           nothing fits that well. go to KILL TEST now
 the numbers look perfect  check the code against the definition at p = 11
 you've proved it          no you haven't. find the step you're proudest
                           of & look there first
 going in circles          that's the drone. draw one new place
 it's all just beautiful   write an equation or come home
```
