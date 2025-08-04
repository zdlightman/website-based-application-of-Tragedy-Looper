# Tragedy Looper - Changelog

## [1.0.2] - 2024-08-04

### Added
- **Image-Based Token System**: Replaced solid color tokens with actual token images
  - Intrigue, Goodwill, and Paranoia tokens now use corresponding PNG images
  - Counter buttons display token images instead of colored backgrounds
  - On-location tokens use scaled images with count overlays
  - Enhanced visual consistency with game theme
- **Location Background Images**: Added thematic background images to all four locations
  - Hospital, Shrine, City, and School locations now have corresponding background images
  - Images automatically scale to fill location areas while maintaining aspect ratio
  - Enhanced visual immersion and location identification
- **Status Panel**: Added comprehensive game status tracking
  - Days counter showing current game day
  - Incidents counter tracking triggered events
  - Loops counter showing time loop iterations
  - Phase counter displaying current game phase
  - Clean, centered layout with consistent styling

### Changed
- **Location UI Refinements**:
  - Removed gaps between location areas for seamless grid appearance
  - Eliminated rounded corners for sharp, modern look
  - Adjusted aspect ratios to match background image proportions
  - Enhanced text readability with shadows and backdrop filters
  - Removed location title text overlays for cleaner visual design
- **Hover Effect Enhancement**: Replaced floating animation with subtle highlight frame
  - Removed `translateY(-2px)` transform that caused floating effect
  - Added golden glow effect with `box-shadow` for elegant highlighting
  - Maintains smooth transitions while eliminating distracting movement
- **Token Button Simplification**: Streamlined counter button interface
  - Changed button text to single letters (I, G, P) with tooltips
  - Reduced visual clutter while maintaining functionality
  - Added descriptive tooltips for accessibility

### Technical Improvements
- **Image Asset Management**: Organized static images directory structure
  - Copied and renamed token images for consistent naming
  - Integrated location background images with proper scaling
  - Maintained responsive design across all image implementations
- **CSS Optimization**: Streamlined location area styling
  - Removed redundant text overlay styles
  - Optimized background image properties for consistent display
  - Enhanced character list visibility over background images

### Visual Enhancements
- **Location Area Styling**: Comprehensive visual improvements
  - Background images with `cover` sizing and center positioning
  - Character items with backdrop blur and dark overlays for readability
  - Location titles with enhanced shadows and background effects
  - Consistent aspect ratios matching image proportions
- **Token Visual System**: Complete visual overhaul of token system
  - Image-based tokens instead of solid colors
  - Proper sizing and positioning for both buttons and on-location tokens
  - Enhanced hover effects with scaling and glow
  - Improved text contrast and readability

## [1.0.1] - 2024-08-04

### Added
- **Click-based Token Placement System**: Replaced complex drag-and-drop with intuitive click-to-place system
  - Three counter buttons: Intrigue (red), Goodwill (green), Paranoia (orange)
  - Visual placement hints guide user interaction
  - Tokens appear as colored circles on locations with count display
  - Smart token management (updates count instead of creating duplicates)
- **PDF Content Extraction**: Extracted and organized all game materials from PDF files
  - Player's Handbook (62KB) - Complete game rules and mechanics
  - Mastermind Handbook (83KB) - Teaching guide with 10 pre-made scripts
  - Mastermind Handbook Advanced (57KB) - Advanced strategies and expansion content
  - Midnight Zone Expansion (20KB) - Lies and deception mechanics
  - Midnight Zone Scripts (61KB) - 12 pre-made scripts for expansion
  - Cosmic Mythology Expansion (25KB) - Horror-themed mechanics
- **Game Interface Enhancements**:
  - Status panel with Days, Incidents, Loops, and Phase tracking
  - Control buttons (Undo, Undo Phase, Confirm)
  - Protagonist panels with action cards
  - Mastermind's hand with all action cards
  - Real-time game log with timestamped entries
  - Script card area for game information

### Changed
- **Token Placement UX**: Simplified from drag-and-drop to click-based system
  - More reliable across all browsers
  - Mobile-friendly touch interaction
  - Clear visual feedback and guidance
  - Better error prevention and user experience

### Technical Improvements
- **CSRF Protection Fix**: Resolved HTTP 400 errors by exempting API endpoints from CSRF protection
- **Enhanced Error Handling**: Added detailed error messages and debugging tools
- **Game State Management**: Implemented comprehensive state tracking for tokens, actions, and game progress
- **Visual Token System**: Dynamic token creation with random positioning and hover effects

### Documentation
- **Extracted PDFs README**: Comprehensive documentation of all extracted game materials
- **File Organization**: Renamed all extracted files with descriptive names based on content
- **Content Summary**: Detailed breakdown of game mechanics, expansions, and materials

### Game Mechanics Extracted
- **Core System**: Time loop mechanics, character roles, action cards, counter system
- **Expansions**: Midnight Zone (lies/deception), Mystery Circle (detective), Prime Evil (gothic horror), Cosmic Mythology (cosmic horror)
- **Scripts**: 22+ pre-made scripts ranging from beginner to expert difficulty
- **Characters**: 18+ characters with unique abilities and hidden roles
- **Plots**: Main plots and subplots with victory conditions
- **Incidents**: Scheduled events that can trigger tragedies

## [1.0.0] - 2024-08-03

### Added
- Initial Flask application setup
- Basic homepage with game introduction
- Game page template with location grid
- Static file serving for game assets
- CSRF protection with Flask-WTF
- Health check endpoint
- Basic routing structure

### Technical
- Flask app factory pattern
- Custom static file serving for download/pic directory
- Bootstrap 5 integration
- Font Awesome icons
- Responsive design with modern styling 