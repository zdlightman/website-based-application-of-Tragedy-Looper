from flask import Blueprint, render_template, request, jsonify
import os
import traceback
from .game_engine import TragedyLooperGameEngine, LocationType, GameCharacter, CharacterState, CharacterRole, Plot, PlotType, Incident, Script

bp = Blueprint('main', __name__)

# Global game engine instance
game_engine = TragedyLooperGameEngine()

@bp.route('/')
def index():
    """Homepage route."""
    return render_template('website/index.html')

@bp.route('/game')
def game():
    """Game page route."""
    return render_template('website/game.html')

@bp.route('/cards')
def cards():
    """Card list page route."""
    from .database import SessionLocal, get_all_characters
    
    db = SessionLocal()
    try:
        characters = get_all_characters(db)
        return render_template('website/cards.html', characters=characters)
    finally:
        db.close()

@bp.route('/api/test')
def test_api():
    """Test API endpoint to verify server is working."""
    return jsonify({
        'status': 'success',
        'message': 'API is working correctly',
        'game_engine_initialized': game_engine is not None
    })

@bp.route('/api/game/start', methods=['POST'])
def start_game():
    """API endpoint to start a new game."""
    try:
        # Check if request has JSON content
        if not request.is_json:
            return jsonify({
                'status': 'error',
                'message': 'Request must be JSON'
            }), 400
        
        data = request.get_json()
        if not data:
            return jsonify({
                'status': 'error',
                'message': 'No JSON data received'
            }), 400
        
        player_name = data.get('player_name', 'Player')
        
        # Create a simple script for testing
        test_script = create_test_script()
        
        # Initialize game with test script
        game_engine.initialize_game(
            script=test_script,
            protagonist_names=[player_name, "Protagonist 2", "Protagonist 3"],
            mastermind_name="Mastermind"
        )
        
        return jsonify({
            'status': 'success', 
            'game_state': game_engine.get_game_state(),
            'message': f'Game started successfully with player: {player_name}'
        })
        
    except Exception as e:
        print(f"Error in start_game: {str(e)}")
        print(f"Traceback: {traceback.format_exc()}")
        return jsonify({
            'status': 'error',
            'message': f'Failed to start game: {str(e)}'
        }), 500

@bp.route('/api/game/action', methods=['POST'])
def game_action():
    """API endpoint for game actions."""
    try:
        data = request.get_json()
        action_type = data.get('action_type')
        target = data.get('target')
        
        # Convert target to LocationType if it's a location
        target_location = None
        if target in ['hospital', 'shrine', 'city', 'school']:
            target_location = LocationType(target)
        
        # Play the action card
        game_engine.play_action_card("Player", f"card_{action_type}", None, target_location)
        
        # Resolve action cards
        game_engine.resolve_action_cards()
        
        # Check for incidents
        game_engine.check_incidents()
        
        # Advance day if needed
        if len(game_engine.played_cards) >= 6:  # All players have played
            game_engine.advance_day()
        
        return jsonify({
            'status': 'success',
            'message': f'Action {action_type} on {target} completed',
            'game_state': game_engine.get_game_state()
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@bp.route('/api/game/reset', methods=['POST'])
def reset_game():
    """API endpoint to reset the game loop."""
    try:
        game_engine.start_new_loop()
        return jsonify({
            'status': 'success',
            'message': 'Game loop reset',
            'game_state': game_engine.get_game_state()
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@bp.route('/api/game/state', methods=['GET'])
def get_game_state():
    """API endpoint to get current game state."""
    try:
        return jsonify({
            'status': 'success',
            'game_state': game_engine.get_game_state()
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

def create_test_script():
    """Create a test script for the game."""
    # Create test characters
    characters = [
        GameCharacter(
            character_id="doctor",
            name="Doctor",
            starting_location=LocationType.HOSPITAL,
            paranoia_limit=3,
            goodwill_ability="Heal characters",
            traits=["Medical"]
        ),
        GameCharacter(
            character_id="shrine_maiden",
            name="Shrine Maiden",
            starting_location=LocationType.SHRINE,
            paranoia_limit=2,
            goodwill_ability="Reveal roles",
            traits=["Religious"]
        ),
        GameCharacter(
            character_id="student",
            name="Student",
            starting_location=LocationType.SCHOOL,
            paranoia_limit=4,
            traits=["Young"]
        ),
        GameCharacter(
            character_id="office_worker",
            name="Office Worker",
            starting_location=LocationType.CITY,
            paranoia_limit=3,
            traits=["Professional"]
        )
    ]
    
    # Create test plot
    main_plot = Plot(
        plot_id="murder_plan",
        name="Murder Plan",
        plot_type=PlotType.MAIN_PLOT,
        required_roles=[CharacterRole.KEY_PERSON, CharacterRole.BRAIN, CharacterRole.KILLER],
        loss_conditions=["Key Person dies"],
        plot_rules=["At loop end, if Key Person is dead, Protagonists lose"]
    )
    
    # Create test incidents
    incidents = [
        Incident(
            incident_id="murder_day_3",
            name="Murder",
            day_number=3,
            culprit_character_id="student",
            effect_description="One character in the same location as the culprit dies"
        )
    ]
    
    # Create script
    script = Script(
        script_id="test_script",
        name="Test Script",
        main_plot=main_plot,
        subplots=[],
        characters=characters,
        incidents=incidents,
        max_loops=3,
        days_per_loop=6,
        tragedy_set="First Steps"
    )
    
    return script 