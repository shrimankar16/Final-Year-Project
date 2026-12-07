# ScholarPath UI Guide

## Overview
This is a modern, professional scholarship finder application with a HirePath-inspired design system. The UI features a clean dashboard layout, AI-powered recommendations, and advanced search capabilities.

## Design System

### Color Palette
- **Primary Green**: `#027546` - Used for success states and highlights
- **Primary Blue**: `#1E36E1` - Main brand color, buttons, and active states
- **Primary Purple**: `#4F46E5` - Accents and hover states
- **Neutral Grays**: `#F9FAFB` to `#111827` - Text and backgrounds

### Typography
- **Font Family**: Inter (sans-serif)
- **Weights**: 300, 400, 500, 600, 700, 800
- **Hierarchy**: 
  - Titles: 2rem-2.5rem, 700-800 weight
  - Headers: 1.5rem-1.75rem, 700 weight
  - Body: 0.9375rem-1rem, 400-500 weight

### Components

#### Sidebar Navigation
- Fixed left sidebar with logo, navigation menu, and user profile
- Active state highlighted with blue background
- Smooth hover transitions
- Icon-based navigation with labels

#### Dashboard
- Welcome header with personalized greeting
- Statistics cards with icons and trend indicators
- Scholarship listings with match percentages
- Application pipeline visualization
- AI match alerts sidebar
- Messages panel

#### Search & Recommendation Forms
- Clean form layouts with proper spacing
- Input validation and focus states
- Responsive grid layouts
- Clear call-to-action buttons

#### Scholarship Cards
- Elevated cards with hover animations
- Match score badges
- Category tags with color coding
- Gradient accent bars on hover
- Modal detail views

#### Statistics
- Large stat cards with gradient backgrounds
- Animated progress bars
- Color-coded visualizations
- Responsive grid layouts

### Key Features

1. **Responsive Design**
   - Mobile-first approach
   - Breakpoints at 768px, 1024px, 1200px
   - Collapsible sidebar on mobile

2. **Animations**
   - Smooth transitions (0.2s-0.3s ease)
   - Hover effects with scale and translate
   - Loading spinners with rotation
   - Progress bar fills with shimmer effects

3. **Accessibility**
   - Semantic HTML structure
   - ARIA labels where needed
   - Keyboard navigation support
   - Focus states on interactive elements

4. **Modern UI Patterns**
   - Glassmorphism effects
   - Gradient backgrounds
   - Elevated cards with shadows
   - Rounded corners (0.5rem-1.5rem)

## Usage

### Running the Application

1. **Install Dependencies**
   ```bash
   cd scholarship-finder-app
   npm install
   ```

2. **Start Development Server**
   ```bash
   npm run dev
   ```

3. **Build for Production**
   ```bash
   npm run build
   ```

### Navigation Structure

- **Dashboard**: Overview of scholarships, stats, and matches
- **Search**: Filter scholarships by criteria
- **AI Recommendations**: Get personalized scholarship matches
- **Analytics**: View detailed statistics and distributions

## Customization

### Changing Colors
Edit the CSS variables in `src/index.css`:

```css
:root {
  --color-green: #027546;
  --color-blue: #1E36E1;
  --color-purple: #4F46E5;
  /* ... */
}
```

### Adding New Components
1. Create component in `src/components/`
2. Create corresponding CSS in `src/styles/`
3. Import and use in parent components

### Modifying Layout
- Sidebar width: Adjust `.sidebar` width in `Sidebar.css`
- Grid columns: Modify `grid-template-columns` in component CSS
- Spacing: Use CSS variables (`--spacing-*`)

## Best Practices

1. **Consistent Spacing**: Use CSS variables for margins and padding
2. **Color Usage**: Use semantic color variables, not hardcoded values
3. **Transitions**: Keep animations smooth (200-300ms)
4. **Shadows**: Use predefined shadow variables for consistency
5. **Border Radius**: Use radius variables for unified look

## Browser Support
- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Performance
- Optimized CSS with minimal specificity
- Efficient animations using transform and opacity
- Lazy loading for modals and dialogs
- Minimal re-renders with React best practices
