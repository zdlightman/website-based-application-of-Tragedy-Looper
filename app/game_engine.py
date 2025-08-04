"""
Tragedy Looper Game Engine
Core game logic and state management
"""

from enum import Enum
from typing import List, Dict, Optional, Set, Union, Any
import random
from dataclasses import dataclass, field
from datetime import datetime
from abc import ABC, abstractmethod

class PlayerRole(Enum):
    """Player roles in the game"""
    PROTAGONIST = "protagonist"
    MASTERMIND = "mastermind"

class CharacterState(Enum):
    """Character states"""
    ALIVE = "alive"
    DEAD = "dead"

class ActionCardType(Enum):
    """Types of action cards"""
    # Protagonist cards
    PARANOIA_PLUS_ONE = "paranoia_plus_one"
    PARANOIA_MINUS_ONE = "paranoia_minus_one"
    GOODWILL_PLUS_ONE = "goodwill_plus_one"
    GOODWILL_PLUS_TWO = "goodwill_plus_two"
    FORBID_INTRIGUE = "forbid_intrigue"
    MOVEMENT_VERTICAL = "movement_vertical"
    MOVEMENT_HORIZONTAL = "movement_horizontal"
    FORBID_MOVEMENT = "forbid_movement"
    
    # Mastermind cards
    MASTERMIND_PARANOIA_PLUS_ONE = "mastermind_paranoia_plus_one"
    MASTERMIND_PARANOIA_MINUS_ONE = "mastermind_paranoia_minus_one"
    FORBID_PARANOIA = "forbid_paranoia"
    FORBID_GOODWILL = "forbid_goodwill"
    INTRIGUE_PLUS_ONE = "intrigue_plus_one"
    INTRIGUE_PLUS_TWO = "intrigue_plus_two"
    MASTERMIND_MOVEMENT_VERTICAL = "mastermind_movement_vertical"
    MASTERMIND_MOVEMENT_HORIZONTAL = "mastermind_movement_horizontal"
    MOVEMENT_DIAGONAL = "movement_diagonal"

class LocationType(Enum):
    """Game locations"""
    HOSPITAL = "hospital"
    SHRINE = "shrine"
    CITY = "city"
    SCHOOL = "school"

class PlotType(Enum):
    """Plot types"""
    MAIN_PLOT = "main_plot"
    SUBPLOT = "subplot"

class CharacterRole(Enum):
    """Character secret roles"""
    KEY_PERSON = "key_person"
    BRAIN = "brain"
    KILLER = "killer"
    LOVER = "lover"
    LOVED_ONE = "loved_one"
    CONSPIRACY_THEORIST = "conspiracy_theorist"
    INFORMER = "informer"
    DOCTOR = "doctor"
    POLICE_OFFICER = "police_officer"
    SHRINE_MAIDEN = "shrine_maiden"
    OFFICE_WORKER = "office_worker"
    STUDENT = "student"
    JOURNALIST = "journalist"
    POP_IDOL = "pop_idol"
    PERSON = "person"  # No special role

class CardSide(Enum):
    """Card sides - front (visible) and back (hidden)"""
    FRONT = "front"
    BACK = "back"

class CardLocation(Enum):
    """Where a card can be located"""
    HAND = "hand"
    PLAYED = "played"
    DISCARDED = "discarded"
    ON_CHARACTER = "on_character"
    ON_LOCATION = "on_location"
    ON_BOARD = "on_board"

class BaseCard(ABC):
    """Abstract base class for all cards in the game"""
    
    def __init__(self, card_id: str, name: str, card_type: str):
        self.card_id = card_id
        self.name = name
        self.card_type = card_type
        self.current_side = CardSide.BACK  # Cards start face down
        self.current_location = CardLocation.HAND
        self.owner: Optional[PlayerRole] = None
        self.target_character_id: Optional[str] = None
        self.target_location: Optional[LocationType] = None
        self.is_played = False
        self.is_resolved = False
        self.metadata: Dict[str, Any] = {}
    
    def flip(self):
        """Flip the card from front to back or vice versa"""
        self.current_side = CardSide.FRONT if self.current_side == CardSide.BACK else CardSide.BACK
    
    def play(self, target_character_id: Optional[str] = None, target_location: Optional[LocationType] = None):
        """Play the card on a target"""
        self.is_played = True
        self.current_location = CardLocation.PLAYED
        self.target_character_id = target_character_id
        self.target_location = target_location
    
    def resolve(self):
        """Mark the card as resolved"""
        self.is_resolved = True
    
    def return_to_hand(self):
        """Return card to hand"""
        self.is_played = False
        self.is_resolved = False
        self.current_location = CardLocation.HAND
        self.target_character_id = None
        self.target_location = None
    
    @abstractmethod
    def get_display_info(self) -> Dict[str, Any]:
        """Get information for display purposes"""
        pass
    
    @abstractmethod
    def can_be_played_on(self, target_type: str, target_id: Optional[str] = None) -> bool:
        """Check if card can be played on given target"""
        pass

@dataclass
class CharacterCard(BaseCard):
    """Represents a character card that can be placed on locations"""
    
    def __init__(self, card_id: str, name: str, character_data: Dict[str, Any]):
        super().__init__(card_id, name, "character")
        self.character_data = character_data
        self.paranoia_limit = character_data.get('paranoia_limit', 0)
        self.starting_location = character_data.get('starting_location')
        self.goodwill_ability = character_data.get('goodwill_ability')
        self.passive_ability = character_data.get('passive_ability')
        self.traits = character_data.get('traits', [])
        self.forbidden_locations = set(character_data.get('forbidden_locations', []))
        self.current_location = character_data.get('starting_location')
        self.state = CharacterState.ALIVE
        self.secret_role = None
        self.goodwill_counters = 0
        self.paranoia_counters = 0
        self.intrigue_counters = 0
    
    def get_display_info(self) -> Dict[str, Any]:
        """Get character card display information"""
        return {
            'card_id': self.card_id,
            'name': self.name,
            'card_type': self.card_type,
            'current_side': self.current_side.value,
            'current_location': self.current_location.value if self.current_location else None,
            'state': self.state.value,
            'paranoia_limit': self.paranoia_limit,
            'goodwill_counters': self.goodwill_counters,
            'paranoia_counters': self.paranoia_counters,
            'intrigue_counters': self.intrigue_counters,
            'secret_role': self.secret_role.value if self.secret_role else None,
            'traits': self.traits,
            'goodwill_ability': self.goodwill_ability,
            'passive_ability': self.passive_ability,
            'forbidden_locations': [loc.value for loc in self.forbidden_locations]
        }
    
    def can_be_played_on(self, target_type: str, target_id: Optional[str] = None) -> bool:
        """Character cards can be placed on locations"""
        return target_type == "location"
    
    def move_to_location(self, location: LocationType):
        """Move character to a new location"""
        if location not in self.forbidden_locations:
            self.current_location = location
            return True
        return False
    
    def add_counter(self, counter_type: str, amount: int = 1):
        """Add counters to character"""
        if counter_type == "goodwill":
            self.goodwill_counters += amount
        elif counter_type == "paranoia":
            self.paranoia_counters += amount
        elif counter_type == "intrigue":
            self.intrigue_counters += amount
    
    def remove_counter(self, counter_type: str, amount: int = 1):
        """Remove counters from character"""
        if counter_type == "goodwill":
            self.goodwill_counters = max(0, self.goodwill_counters - amount)
        elif counter_type == "paranoia":
            self.paranoia_counters = max(0, self.paranoia_counters - amount)
        elif counter_type == "intrigue":
            self.intrigue_counters = max(0, self.intrigue_counters - amount)
    
    def die(self):
        """Mark character as dead"""
        self.state = CharacterState.DEAD
    
    def revive(self):
        """Mark character as alive"""
        self.state = CharacterState.ALIVE

@dataclass
class ActionCard(BaseCard):
    """Represents an action card that can be played on characters or locations"""
    
    def __init__(self, card_id: str, name: str, card_type: ActionCardType, owner: PlayerRole, 
                 effect_description: str, once_per_loop: bool = False):
        super().__init__(card_id, name, "action")
        self.action_type = card_type
        self.owner = owner
        self.effect_description = effect_description
        self.once_per_loop = once_per_loop
        self.used_this_loop = False
    
    def get_display_info(self) -> Dict[str, Any]:
        """Get action card display information"""
        return {
            'card_id': self.card_id,
            'name': self.name,
            'card_type': self.card_type,
            'action_type': self.action_type.value,
            'current_side': self.current_side.value,
            'current_location': self.current_location.value,
            'owner': self.owner.value,
            'effect_description': self.effect_description,
            'once_per_loop': self.once_per_loop,
            'used_this_loop': self.used_this_loop,
            'target_character_id': self.target_character_id,
            'target_location': self.target_location.value if self.target_location else None
        }
    
    def can_be_played_on(self, target_type: str, target_id: Optional[str] = None) -> bool:
        """Check if action card can be played on target"""
        if target_type == "character":
            return self._can_target_character()
        elif target_type == "location":
            return self._can_target_location()
        return False
    
    def _can_target_character(self) -> bool:
        """Check if card can target characters"""
        character_targeting_cards = [
            ActionCardType.PARANOIA_PLUS_ONE,
            ActionCardType.PARANOIA_MINUS_ONE,
            ActionCardType.GOODWILL_PLUS_ONE,
            ActionCardType.GOODWILL_PLUS_TWO,
            ActionCardType.MOVEMENT_VERTICAL,
            ActionCardType.MOVEMENT_HORIZONTAL,
            ActionCardType.FORBID_MOVEMENT,
            ActionCardType.MASTERMIND_PARANOIA_PLUS_ONE,
            ActionCardType.MASTERMIND_PARANOIA_MINUS_ONE,
            ActionCardType.FORBID_PARANOIA,
            ActionCardType.FORBID_GOODWILL,
            ActionCardType.INTRIGUE_PLUS_ONE,
            ActionCardType.INTRIGUE_PLUS_TWO,
            ActionCardType.MASTERMIND_MOVEMENT_VERTICAL,
            ActionCardType.MASTERMIND_MOVEMENT_HORIZONTAL,
            ActionCardType.MOVEMENT_DIAGONAL
        ]
        return self.action_type in character_targeting_cards
    
    def _can_target_location(self) -> bool:
        """Check if card can target locations"""
        location_targeting_cards = [
            ActionCardType.INTRIGUE_PLUS_ONE,
            ActionCardType.INTRIGUE_PLUS_TWO,
            ActionCardType.FORBID_INTRIGUE
        ]
        return self.action_type in location_targeting_cards
    
    def mark_used_this_loop(self):
        """Mark card as used this loop"""
        self.used_this_loop = True
    
    def reset_loop_usage(self):
        """Reset loop usage flag"""
        self.used_this_loop = False

class CardManager:
    """Manages all cards in the game"""
    
    def __init__(self):
        self.character_cards: Dict[str, CharacterCard] = {}
        self.action_cards: Dict[str, ActionCard] = {}
        self.mastermind_hand: List[str] = []  # Card IDs
        self.protagonist_hands: Dict[str, List[str]] = {}  # Player name -> Card IDs
        self.played_cards: List[str] = []  # Card IDs
        self.discarded_cards: List[str] = []  # Card IDs
    
    def add_character_card(self, character_card: CharacterCard):
        """Add a character card to the manager"""
        self.character_cards[character_card.card_id] = character_card
    
    def add_action_card(self, action_card: ActionCard):
        """Add an action card to the manager"""
        self.action_cards[action_card.card_id] = action_card
        if action_card.owner == PlayerRole.MASTERMIND:
            self.mastermind_hand.append(action_card.card_id)
        else:
            # Add to protagonist hands (will be distributed later)
            pass
    
    def distribute_protagonist_cards(self, protagonist_names: List[str]):
        """Distribute action cards to protagonist players"""
        protagonist_cards = [card_id for card_id, card in self.action_cards.items() 
                           if card.owner == PlayerRole.PROTAGONIST]
        
        # Simple distribution - each protagonist gets equal number
        cards_per_player = len(protagonist_cards) // len(protagonist_names)
        remaining_cards = len(protagonist_cards) % len(protagonist_names)
        
        start_idx = 0
        for i, player_name in enumerate(protagonist_names):
            end_idx = start_idx + cards_per_player + (1 if i < remaining_cards else 0)
            self.protagonist_hands[player_name] = protagonist_cards[start_idx:end_idx]
            start_idx = end_idx
    
    def get_player_hand(self, player_name: str) -> List[ActionCard]:
        """Get action cards in player's hand"""
        if player_name == "mastermind":
            return [self.action_cards[card_id] for card_id in self.mastermind_hand]
        else:
            card_ids = self.protagonist_hands.get(player_name, [])
            return [self.action_cards[card_id] for card_id in card_ids]
    
    def play_card(self, card_id: str, target_character_id: Optional[str] = None, 
                  target_location: Optional[LocationType] = None):
        """Play a card"""
        if card_id in self.action_cards:
            card = self.action_cards[card_id]
            card.play(target_character_id, target_location)
            self.played_cards.append(card_id)
            
            # Remove from hand
            if card.owner == PlayerRole.MASTERMIND:
                if card_id in self.mastermind_hand:
                    self.mastermind_hand.remove(card_id)
            else:
                for player_hand in self.protagonist_hands.values():
                    if card_id in player_hand:
                        player_hand.remove(card_id)
                        break
    
    def resolve_played_cards(self):
        """Resolve all played cards and return them to hands"""
        for card_id in self.played_cards:
            card = self.action_cards.get(card_id)
            if card:
                if card.once_per_loop and card.used_this_loop:
                    # Keep card out of hand for this loop
                    card.mark_used_this_loop()
                else:
                    card.return_to_hand()
                    # Return to appropriate hand
                    if card.owner == PlayerRole.MASTERMIND:
                        self.mastermind_hand.append(card_id)
                    else:
                        # Find which protagonist had this card
                        for player_name, hand in self.protagonist_hands.items():
                            if card_id not in hand:  # This player didn't have it
                                continue
                            # This player should get it back
                            break
                        # For simplicity, just add to first protagonist hand
                        if self.protagonist_hands:
                            first_player = list(self.protagonist_hands.keys())[0]
                            self.protagonist_hands[first_player].append(card_id)
        
        self.played_cards.clear()
    
    def get_all_cards_state(self) -> Dict[str, Any]:
        """Get complete state of all cards"""
        return {
            'character_cards': {card_id: card.get_display_info() 
                              for card_id, card in self.character_cards.items()},
            'action_cards': {card_id: card.get_display_info() 
                           for card_id, card in self.action_cards.items()},
            'mastermind_hand': self.mastermind_hand,
            'protagonist_hands': self.protagonist_hands,
            'played_cards': self.played_cards,
            'discarded_cards': self.discarded_cards
        }

@dataclass
class GameCharacter:
    """Represents a character in the game"""
    character_id: str
    name: str
    starting_location: LocationType
    paranoia_limit: int
    goodwill_ability: Optional[str] = None
    passive_ability: Optional[str] = None
    traits: List[str] = field(default_factory=list)
    forbidden_locations: Set[LocationType] = field(default_factory=set)
    current_location: Optional[LocationType] = None
    state: CharacterState = CharacterState.ALIVE
    secret_role: Optional[CharacterRole] = None
    goodwill_counters: int = 0
    paranoia_counters: int = 0
    intrigue_counters: int = 0

# Removed duplicate ActionCard dataclass - using the class version instead

@dataclass
class GameLocation:
    """Represents a location on the board"""
    location_type: LocationType
    intrigue_counters: int = 0
    characters_present: List[str] = field(default_factory=list)

@dataclass
class Incident:
    """Represents a scheduled incident"""
    incident_id: str
    name: str
    day_number: int
    culprit_character_id: str
    effect_description: str
    conditions_met: bool = False

@dataclass
class Plot:
    """Represents a plot in the game"""
    plot_id: str
    name: str
    plot_type: PlotType
    required_roles: List[CharacterRole]
    loss_conditions: List[str]
    plot_rules: List[str]

@dataclass
class Script:
    """Represents a complete game script"""
    script_id: str
    name: str
    main_plot: Plot
    subplots: List[Plot]
    characters: List[GameCharacter]
    incidents: List[Incident]
    max_loops: int
    days_per_loop: int
    tragedy_set: str
    special_rules: List[str] = field(default_factory=list)

class TragedyLooperGameEngine:
    """Main game engine for Tragedy Looper"""
    
    def __init__(self):
        self.current_script: Optional[Script] = None
        self.current_loop: int = 0
        self.current_day: int = 1
        self.max_loops: int = 3
        self.days_per_loop: int = 6
        self.protagonists: List[str] = []
        self.mastermind: str = ""
        self.current_leader: str = ""
        self.game_characters: Dict[str, GameCharacter] = {}
        self.game_locations: Dict[LocationType, GameLocation] = {}
        self.card_manager = CardManager()  # New card management system
        self.game_log: List[Dict] = []
        self.table_talk_enabled: bool = True
        self.game_state: str = "setup"  # setup, playing, loop_end, final_guess, game_over
        
    def initialize_game(self, script: Script, protagonist_names: List[str], mastermind_name: str):
        """Initialize a new game with the given script and players"""
        self.current_script = script
        self.protagonists = protagonist_names
        self.mastermind = mastermind_name
        self.current_leader = protagonist_names[0] if protagonist_names else ""
        self.max_loops = script.max_loops
        self.days_per_loop = script.days_per_loop
        
        # Initialize character cards
        for character in script.characters:
            self.game_characters[character.character_id] = character
            character.current_location = character.starting_location
            
            # Create character card
            character_data = {
                'paranoia_limit': character.paranoia_limit,
                'starting_location': character.starting_location,
                'goodwill_ability': character.goodwill_ability,
                'passive_ability': character.passive_ability,
                'traits': character.traits,
                'forbidden_locations': character.forbidden_locations
            }
            character_card = CharacterCard(
                card_id=f"char_{character.character_id}",
                name=character.name,
                character_data=character_data
            )
            self.card_manager.add_character_card(character_card)
            
        # Initialize locations
        for location_type in LocationType:
            self.game_locations[location_type] = GameLocation(location_type=location_type)
            
        # Initialize action cards
        self._initialize_action_cards()
        
        # Distribute protagonist cards
        self.card_manager.distribute_protagonist_cards(protagonist_names)
        
        # Reset loop state
        self._reset_loop_state()
        
        self.game_state = "playing"
        self._add_game_log_entry("Game initialized", "info")
        
    def _initialize_action_cards(self):
        """Initialize action cards for all players"""
        card_id = 0
        
        # Protagonist cards
        protagonist_cards = [
            (ActionCardType.PARANOIA_PLUS_ONE, "Paranoia +1", "Place 1 Paranoia counter on this character", False),
            (ActionCardType.PARANOIA_MINUS_ONE, "Paranoia -1", "Remove 1 Paranoia counter from this character", True),
            (ActionCardType.GOODWILL_PLUS_ONE, "Goodwill +1", "Place 1 Goodwill counter on this character", False),
            (ActionCardType.GOODWILL_PLUS_TWO, "Goodwill +2", "Place 2 Goodwill counters on this character", True),
            (ActionCardType.FORBID_INTRIGUE, "Forbid Intrigue", "Prevent Intrigue placement", False),
            (ActionCardType.MOVEMENT_VERTICAL, "Movement - Vertical", "Move character up or down", False),
            (ActionCardType.MOVEMENT_HORIZONTAL, "Movement - Horizontal", "Move character left or right", False),
            (ActionCardType.FORBID_MOVEMENT, "Forbid Movement", "Prevent movement", True)
        ]
        
        for protagonist in self.protagonists:
            for card_type, name, effect_description, once_per_loop in protagonist_cards:
                action_card = ActionCard(
                    card_id=f"card_{card_id}",
                    name=name,
                    card_type=card_type,
                    owner=PlayerRole.PROTAGONIST,
                    effect_description=effect_description,
                    once_per_loop=once_per_loop
                )
                self.card_manager.add_action_card(action_card)
                card_id += 1
                
        # Mastermind cards
        mastermind_cards = [
            (ActionCardType.MASTERMIND_PARANOIA_PLUS_ONE, "Paranoia +1", "Place 1 Paranoia counter on this character", False),
            (ActionCardType.MASTERMIND_PARANOIA_PLUS_ONE, "Paranoia +1", "Place 1 Paranoia counter on this character", False),  # 2 cards
            (ActionCardType.MASTERMIND_PARANOIA_MINUS_ONE, "Paranoia -1", "Remove 1 Paranoia counter from this character", False),
            (ActionCardType.FORBID_PARANOIA, "Forbid Paranoia", "Prevent Paranoia changes", False),
            (ActionCardType.FORBID_GOODWILL, "Forbid Goodwill", "Prevent Goodwill changes", False),
            (ActionCardType.INTRIGUE_PLUS_ONE, "Intrigue +1", "Place 1 Intrigue counter on character or location", False),
            (ActionCardType.INTRIGUE_PLUS_TWO, "Intrigue +2", "Place 2 Intrigue counters on character or location", True),
            (ActionCardType.MASTERMIND_MOVEMENT_VERTICAL, "Movement - Vertical", "Move character up or down", False),
            (ActionCardType.MASTERMIND_MOVEMENT_HORIZONTAL, "Movement - Horizontal", "Move character left or right", False),
            (ActionCardType.MOVEMENT_DIAGONAL, "Movement - Diagonal", "Move character diagonally", True)
        ]
        
        for card_type, name, effect_description, once_per_loop in mastermind_cards:
            action_card = ActionCard(
                card_id=f"card_{card_id}",
                name=name,
                card_type=card_type,
                owner=PlayerRole.MASTERMIND,
                effect_description=effect_description,
                once_per_loop=once_per_loop
            )
            self.card_manager.add_action_card(action_card)
            card_id += 1
            
    def _reset_loop_state(self):
        """Reset the game state for a new loop"""
        self.current_day = 1
        
        # Reset character positions and counters
        for character in self.game_characters.values():
            character.current_location = character.starting_location
            character.goodwill_counters = 0
            character.paranoia_counters = 0
            character.intrigue_counters = 0
            character.state = CharacterState.ALIVE
            
        # Reset character cards
        for character_card in self.card_manager.character_cards.values():
            character_card.current_location = character_card.starting_location
            character_card.goodwill_counters = 0
            character_card.paranoia_counters = 0
            character_card.intrigue_counters = 0
            character_card.state = CharacterState.ALIVE
            character_card.current_side = CardSide.BACK  # Start face down
            
        # Reset action cards
        for action_card in self.card_manager.action_cards.values():
            action_card.reset_loop_usage()
            action_card.return_to_hand()
            
        # Reset location counters
        for location in self.game_locations.values():
            location.intrigue_counters = 0
            location.characters_present = []
            
        # Update character locations
        self._update_character_locations()
        
    def _update_character_locations(self):
        """Update which characters are present at each location"""
        for location in self.game_locations.values():
            location.characters_present = []
            
        for character in self.game_characters.values():
            if character.current_location and character.state == CharacterState.ALIVE:
                self.game_locations[character.current_location].characters_present.append(character.character_id)
                
    def _add_game_log_entry(self, message: str, log_type: str = "info"):
        """Add an entry to the game log"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "message": message,
            "type": log_type,
            "day": self.current_day,
            "loop": self.current_loop
        }
        self.game_log.append(log_entry)
        
    def play_action_card(self, player_name: str, card_id: str, target_character_id: Optional[str] = None, target_location: Optional[LocationType] = None):
        """Play an action card"""
        if card_id not in self.action_cards:
            raise ValueError(f"Card {card_id} not found")
            
        card = self.action_cards[card_id]
        
        # Validate target
        if target_character_id and target_character_id not in self.game_characters:
            raise ValueError(f"Character {target_character_id} not found")
            
        if target_location and target_location not in LocationType:
            raise ValueError(f"Invalid location {target_location}")
            
        # Set targets
        card.target_character_id = target_character_id
        card.target_location = target_location
        
        # Add to played cards
        self.played_cards.append(card)
        
        self._add_game_log_entry(f"{player_name} played {card.card_type.value}", "action")
        
    def resolve_action_cards(self):
        """Resolve all played action cards"""
        if not self.played_cards:
            return
            
        # Sort cards by resolution priority
        self.played_cards.sort(key=lambda card: self._get_card_priority(card))
        
        # Resolve cards
        for card in self.played_cards:
            self._resolve_single_card(card)
            
        # Clear played cards
        self.played_cards = []
        
    def _get_card_priority(self, card: ActionCard) -> int:
        """Get resolution priority for a card (lower number = higher priority)"""
        priority_map = {
            ActionCardType.FORBID_MOVEMENT: 1,
            ActionCardType.MOVEMENT_VERTICAL: 2,
            ActionCardType.MOVEMENT_HORIZONTAL: 2,
            ActionCardType.MOVEMENT_DIAGONAL: 2,
            ActionCardType.FORBID_PARANOIA: 3,
            ActionCardType.FORBID_GOODWILL: 3,
            ActionCardType.FORBID_INTRIGUE: 3,
            # All other cards have priority 4
        }
        return priority_map.get(card.card_type, 4)
        
    def _resolve_single_card(self, card: ActionCard):
        """Resolve a single action card"""
        if card.target_character_id:
            character = self.game_characters[card.target_character_id]
            self._apply_card_effect_to_character(card, character)
        elif card.target_location:
            location = self.game_locations[card.target_location]
            self._apply_card_effect_to_location(card, location)
            
    def _apply_card_effect_to_character(self, card: ActionCard, character: GameCharacter):
        """Apply card effect to a character"""
        if card.card_type == ActionCardType.PARANOIA_PLUS_ONE:
            character.paranoia_counters += 1
            self._add_game_log_entry(f"{character.name} gained 1 Paranoia", "effect")
        elif card.card_type == ActionCardType.PARANOIA_MINUS_ONE:
            if character.paranoia_counters > 0:
                character.paranoia_counters -= 1
                self._add_game_log_entry(f"{character.name} lost 1 Paranoia", "effect")
        elif card.card_type == ActionCardType.GOODWILL_PLUS_ONE:
            character.goodwill_counters += 1
            self._add_game_log_entry(f"{character.name} gained 1 Goodwill", "effect")
        elif card.card_type == ActionCardType.GOODWILL_PLUS_TWO:
            character.goodwill_counters += 2
            self._add_game_log_entry(f"{character.name} gained 2 Goodwill", "effect")
        # Add more card effects as needed
        
    def _apply_card_effect_to_location(self, card: ActionCard, location: GameLocation):
        """Apply card effect to a location"""
        if card.card_type == ActionCardType.INTRIGUE_PLUS_ONE:
            location.intrigue_counters += 1
            self._add_game_log_entry(f"{location.location_type.value} gained 1 Intrigue", "effect")
        elif card.card_type == ActionCardType.INTRIGUE_PLUS_TWO:
            location.intrigue_counters += 2
            self._add_game_log_entry(f"{location.location_type.value} gained 2 Intrigue", "effect")
        # Add more location effects as needed
        
    def check_incidents(self):
        """Check if any incidents should occur on the current day"""
        if not self.current_script:
            return
            
        for incident in self.current_script.incidents:
            if incident.day_number == self.current_day:
                self._check_single_incident(incident)
                
    def _check_single_incident(self, incident: Incident):
        """Check if a single incident should occur"""
        culprit = self.game_characters.get(incident.culprit_character_id)
        
        if not culprit or culprit.state == CharacterState.DEAD:
            self._add_game_log_entry(f"No incident occurred on day {self.current_day}", "info")
            return
            
        if culprit.paranoia_counters < culprit.paranoia_limit:
            self._add_game_log_entry(f"No incident occurred on day {self.current_day}", "info")
            return
            
        # Incident occurs
        self._resolve_incident(incident)
        
    def _resolve_incident(self, incident: Incident):
        """Resolve an incident"""
        self._add_game_log_entry(f"Incident occurred: {incident.name}", "warning")
        # Add specific incident resolution logic here
        
    def advance_day(self):
        """Advance to the next day"""
        self.current_day += 1
        
        if self.current_day > self.days_per_loop:
            self._end_loop()
        else:
            self._add_game_log_entry(f"Day {self.current_day} begins", "info")
            
    def _end_loop(self):
        """End the current loop"""
        self.current_loop += 1
        
        if self.current_loop > self.max_loops:
            self.game_state = "final_guess"
            self._add_game_log_entry("Final loop completed. Time for Final Guess!", "warning")
        else:
            self.game_state = "loop_end"
            self._add_game_log_entry(f"Loop {self.current_loop - 1} ended. Starting loop {self.current_loop}", "info")
            
    def start_new_loop(self):
        """Start a new loop"""
        if self.game_state != "loop_end":
            raise ValueError("Cannot start new loop in current game state")
            
        self._reset_loop_state()
        self.game_state = "playing"
        self._add_game_log_entry(f"Loop {self.current_loop} begins", "info")
        
    def get_game_state(self) -> Dict:
        """Get current game state for API response"""
        return {
            "current_loop": self.current_loop,
            "current_day": self.current_day,
            "max_loops": self.max_loops,
            "days_per_loop": self.days_per_loop,
            "current_leader": self.current_leader,
            "game_state": self.game_state,
            "characters": {char_id: {
                "name": char.name,
                "current_location": char.current_location.value if char.current_location else None,
                "state": char.state.value,
                "goodwill_counters": char.goodwill_counters,
                "paranoia_counters": char.paranoia_counters,
                "intrigue_counters": char.intrigue_counters,
                "paranoia_limit": char.paranoia_limit
            } for char_id, char in self.game_characters.items()},
            "locations": {loc_type.value: {
                "intrigue_counters": loc.intrigue_counters,
                "characters_present": loc.characters_present
            } for loc_type, loc in self.game_locations.items()},
            "cards": self.card_manager.get_all_cards_state(),
            "game_log": self.game_log[-20:] if self.game_log else [],  # Last 20 entries
            "protagonists": self.protagonists,
            "mastermind": self.mastermind
        } 