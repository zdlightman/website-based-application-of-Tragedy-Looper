# Tragedy Looper - Game Terminology Baseline

## Game Overview
**Tragedy Looper** is a time-loop deduction board game where players must investigate characters and prevent tragedies through strategic thinking and deduction.

## Core Game Concepts

### Player Roles
- **Protagonists** (1-3 players): The detectives trying to solve the mystery and prevent tragedies
- **Mastermind** (1 player): The game master who controls the mystery and tries to trigger tragedies

### Victory Conditions
- **Protagonists Win**: If they don't fulfill any loss conditions AND don't die during at least one loop, OR succeed in the Final Guess
- **Mastermind Wins**: If the Protagonists lose (fulfill loss conditions or die) in every single loop, unless they succeed in the Final Guess

## Game Components

### Boards
- **Location Board**: Shows the game world with locations (Hospital, Shrine, City, School)
- **Data Board**: Tracks current day, incidents, and loop count

### Cards
- **Character Cards** (18 total): Represent NPCs with abilities and secret roles
- **Action Cards** (34 total): Used by players to affect characters and locations
- **Script Cards** (20 total): Define the scenario, plots, and character roles

### Counters/Tokens
- **Goodwill Counters**: Represent character friendship toward Protagonists
- **Paranoia Counters**: Represent character fear/panic levels
- **Intrigue Counters**: Represent secrecy/conspiracies (Mastermind only)
- **Loop Marker**: Tracks current loop number
- **Day Marker**: Tracks current day
- **Incident Markers**: Mark when incidents will occur

## Character System

### Character States
- **Alive**: Card placed vertically, can use abilities
- **Dead/Corpse**: Card placed sideways, no abilities, no traits, but Goodwill counters remain

### Character Components
1. **Card Name**: Character's name
2. **Paranoia Limit**: Maximum paranoia before panic triggers incidents
3. **Locations**: Starting location (white) and forbidden locations (crossed out)
4. **Traits**: Character's special characteristics
5. **Goodwill Ability**: Special ability unlocked with sufficient Goodwill
6. **Passive Ability**: Always active ability (resolved by Mastermind)

## Action Cards

### Protagonist Cards
- **Paranoia +1**: Add 1 paranoia counter
- **Paranoia -1**: Remove 1 paranoia counter (once per loop)
- **Goodwill +1**: Add 1 goodwill counter
- **Goodwill +2**: Add 2 goodwill counters (once per loop)
- **Forbid Intrigue**: Prevent intrigue placement
- **Movement - Vertical**: Move character up or down
- **Movement - Horizontal**: Move character left or right
- **Forbid Movement**: Prevent movement (once per loop)

### Mastermind Cards
- **Paranoia +1**: Add 1 paranoia counter (2 cards)
- **Paranoia -1**: Remove 1 paranoia counter
- **Forbid Paranoia**: Prevent paranoia changes
- **Forbid Goodwill**: Prevent goodwill changes
- **Intrigue +1**: Add 1 intrigue counter
- **Intrigue +2**: Add 2 intrigue counters (once per loop)
- **Movement - Vertical**: Move character up or down
- **Movement - Horizontal**: Move character left or right
- **Movement - Diagonal**: Move character diagonally (once per loop)

## Game Mechanics

### Time Loop System
- **Loop**: One complete playthrough of the script
- **Time Spiral**: Period between loops where players can discuss
- **Loop Limit**: Maximum number of loops allowed (usually 3-4)
- **Day Limit**: Number of days per loop (usually 6-8)

### Movement System
- **Vertical Movement**: Up or down
- **Horizontal Movement**: Left or right
- **Diagonal Movement**: Diagonal direction
- **Movement Combination**: Multiple movements combine to form different directions
- **Forbidden Locations**: Characters cannot enter certain locations

### Counter System
- **Goodwill**: Friendly relationship with Protagonists, enables abilities
- **Paranoia**: Fear level, high paranoia triggers panic and incidents
- **Intrigue**: Secrecy/conspiracies, leads to Protagonist failure

## Plot System

### Plot Types
- **Main Plot**: Central plot defining loss conditions
- **Subplot**: Background plots (1 for First Steps, 2 for Basic Tragedy)

### Tragedy Sets
- **First Steps**: Limited plots and roles for beginners
- **Basic Tragedy**: Full set of plots and roles for experienced players

### Character Roles
- **Key Person**: Important character to protect
- **Brain**: Mastermind behind the plot
- **Killer**: Can kill other characters
- **Lover**: Romantic relationship role
- **Loved One**: Object of romantic affection
- **Conspiracy Theorist**: Spreads rumors
- **Informer**: Reveals secret information
- **Doctor**: Medical professional
- **Police Officer**: Law enforcement
- **Shrine Maiden**: Religious figure
- **Office Worker**: Business professional
- **Student**: School attendee
- **Journalist**: News reporter
- **Pop Idol**: Celebrity figure
- **Person**: Character with no special role

## Incident System
- **Incidents**: Scripted events that occur on specific days
- **Culprits**: Characters responsible for incidents
- **Incident Schedule**: When incidents will occur
- **Incident Types**: Various types of tragic events

## Game Flow

### Setup Phase
1. Choose script and reveal script information
2. Set up boards and place markers
3. Choose first Leader
4. Set Table Talk rules

### Loop Phase
1. **Preparation**: Set up characters and starting conditions
2. **Daily Actions**: Players play action cards simultaneously
3. **Resolution**: Resolve all played cards
4. **Incident Check**: Check if incidents occur
5. **Victory Check**: Check win/loss conditions
6. **Loop End**: If tragedy occurs, start new loop

### Final Phase
- **Final Guess**: Protagonists can attempt to solve the mystery
- **Victory Determination**: Check final win conditions

## Key Terms

### Game Terms
- **Script**: Complete scenario with plots, characters, and incidents
- **Tragedy**: The main event that causes loop restart
- **Incident**: Scripted event that may lead to tragedy
- **Loop**: Complete playthrough of the script
- **Day**: One turn within a loop
- **Leader**: Protagonist who leads the group (rotates each turn)

### Character Terms
- **NPC**: Non-Player Character
- **Corpse**: Dead character
- **Culprit**: Character responsible for an incident
- **Person**: Character with no special role

### Action Terms
- **Forbid**: Prevent an action from occurring
- **Together**: Multiple cards played on same target
- **Precedence**: Order of card resolution
- **Nullify**: Cards that cancel each other out

This baseline provides the fundamental terminology and mechanics for implementing Tragedy Looper as a digital game. 