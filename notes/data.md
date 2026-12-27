# SoccerNet Labels-v2.json

## Where it lives
- Path: data/SoccerNet/<league>/<season>/<match>/Labels-v2.json
- One file per match, 500 matches total
- Each match has two videos, one per half (1_224p.mkv, 2_224p.mkv)

## Top-level fields
| Field | Example | Meaning |
|---|---|---|
| UrlLocal | "england_epl/2014-2015/..." | Match folder path |
| UrlYoutube | "" | Usually empty |
| gameHomeTeam | "Chelsea" | Home team |
| gameAwayTeam | "Burnley" | Away team |
| gameDate | "21/02/2015 - 18:00" | Kickoff date and time |
| gameScore | "1 - 1" | Final score, home - away |
| annotations | [...] | List of events |

## Annotation fields (one per event)
| Field | Example | Meaning |
|---|---|---|
| gameTime | "1 - 12:05" | Half, then mm:ss within that half |
| position | "725000" | Milliseconds from start of that half's video. A string, resets each half |
| label | "Goal" | Event type, one of 17 classes |
| team | "home" | "home", "away", or "not applicable" |
| visibility | "visible" | "visible", or "not shown" if the event happened off camera (e.g. during a replay) |

## Label classes (17)
Penalty, Kick-off, Goal, Substitution, Offside, Shots on target, Shots off target, Clearance, Ball out of play, Throw-in, Foul, Indirect free-kick, Direct free-kick, Corner, Yellow card, Red card, Yellow->red card

## Decisions
- Store (half, position_ms as int) to seek, because each half is a separate video and halves vary in length (stoppage time). A continuous 90-minute clock would drift.
- Parse position with int() when loading, since the JSON stores it as a string.

## Open questions
- Should "not shown" events count when grading the agent? (It can't see them.)