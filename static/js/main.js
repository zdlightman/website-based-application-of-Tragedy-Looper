// Tragedy Looper - Main JavaScript

// Global game state
let gameState = {
    playerName: '',
    currentDay: 1,
    loopCount: 0,
    preventionAttempts: 0,
    gameLog: [],
    characters: [],
    locations: []
};

// Utility functions
function showLoading(element) {
    element.innerHTML = '<div class="spinner mx-auto"></div>';
}

function hideLoading(element, content) {
    element.innerHTML = content;
}

function addGameLog(message, type = 'info') {
    const logEntry = {
        message: message,
        type: type,
        timestamp: new Date().toLocaleTimeString()
    };
    
    gameState.gameLog.push(logEntry);
    updateGameLogDisplay();
}

function updateGameLogDisplay() {
    const gameLogElement = document.getElementById('gameLog');
    if (!gameLogElement) return;
    
    gameLogElement.innerHTML = gameState.gameLog.map(entry => {
        const typeClass = {
            'info': 'text-info',
            'success': 'text-success',
            'warning': 'text-warning',
            'danger': 'text-danger'
        }[entry.type] || 'text-info';
        
        return `
            <div class="log-entry ${typeClass}">
                <small class="text-muted">[${entry.timestamp}]</small>
                ${entry.message}
            </div>
        `;
    }).join('');
    
    // Auto-scroll to bottom
    gameLogElement.scrollTop = gameLogElement.scrollHeight;
}

function updateGameStatus() {
    const statusElement = document.getElementById('gameStatus');
    if (!statusElement) return;
    
    statusElement.innerHTML = `
        <div class="row">
            <div class="col-md-3">
                <i class="fas fa-user me-2"></i>${gameState.playerName}
            </div>
            <div class="col-md-3">
                <i class="fas fa-calendar me-2"></i>Day ${gameState.currentDay}
            </div>
            <div class="col-md-3">
                <i class="fas fa-redo me-2"></i>Loop ${gameState.loopCount}
            </div>
            <div class="col-md-3">
                <i class="fas fa-shield-alt me-2"></i>Preventions: ${gameState.preventionAttempts}
            </div>
        </div>
    `;
}

// API functions
async function startGame(playerName) {
    try {
        const response = await fetch('/api/game/start', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                player_name: playerName
            })
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            gameState = { ...gameState, ...data.game_state };
            updateGameStatus();
            addGameLog(`Welcome, ${gameState.playerName}! Your investigation begins...`, 'success');
            return true;
        } else {
            throw new Error('Failed to start game');
        }
    } catch (error) {
        console.error('Error starting game:', error);
        addGameLog('Failed to start game. Please try again.', 'danger');
        return false;
    }
}

async function performGameAction(actionType, target) {
    try {
        const response = await fetch('/api/game/action', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                action_type: actionType,
                target: target
            })
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            addGameLog(data.message, 'success');
            return true;
        } else {
            throw new Error('Action failed');
        }
    } catch (error) {
        console.error('Error performing action:', error);
        addGameLog(`Failed to perform ${actionType} action.`, 'danger');
        return false;
    }
}

async function resetGameLoop() {
    try {
        const response = await fetch('/api/game/reset', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            }
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            gameState.loopCount++;
            gameState.currentDay = 1;
            gameState.preventionAttempts = 0;
            updateGameStatus();
            addGameLog('Time loop reset. You retain your knowledge from previous attempts.', 'warning');
            return true;
        } else {
            throw new Error('Failed to reset game loop');
        }
    } catch (error) {
        console.error('Error resetting game loop:', error);
        addGameLog('Failed to reset game loop.', 'danger');
        return false;
    }
}

// Event handlers
document.addEventListener('DOMContentLoaded', function() {
    // Initialize any page-specific functionality
    const currentPage = window.location.pathname;
    
    if (currentPage === '/game') {
        // Game page specific initialization
        console.log('Game page loaded');
    }
    
    // Add fade-in animation to elements
    const fadeElements = document.querySelectorAll('.fade-in');
    fadeElements.forEach(element => {
        element.style.opacity = '0';
        element.style.animation = 'fadeIn 0.5s ease-in forwards';
    });
});

// Export functions for use in templates
window.TragedyLooper = {
    startGame,
    performGameAction,
    resetGameLoop,
    addGameLog,
    updateGameStatus,
    gameState
}; 