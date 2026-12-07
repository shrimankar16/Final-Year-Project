# ScholarPath Color Reference Guide

## 🎨 Primary Color Palette

### Brand Colors

#### Green - #027546
**Usage**: Success states, positive indicators, highlights
```css
--color-green: #027546;
```
**Examples**:
- Match badges
- Success messages
- Positive trend indicators
- Part of primary gradient

**RGB**: rgb(2, 117, 70)
**HSL**: hsl(158, 97%, 23%)

---

#### Blue - #1E36E1
**Usage**: Primary brand color, main actions, active states
```css
--color-blue: #1E36E1;
```
**Examples**:
- Primary buttons
- Active navigation items
- Links and CTAs
- Logo accent
- Part of primary gradient

**RGB**: rgb(30, 54, 225)
**HSL**: hsl(233, 77%, 50%)

---

#### Purple - #4F46E5
**Usage**: Accents, hover states, secondary actions
```css
--color-purple: #4F46E5;
```
**Examples**:
- Button hover states
- Accent elements
- Badges
- Part of primary gradient

**RGB**: rgb(79, 70, 229)
**HSL**: hsl(243, 75%, 59%)

---

### Neutral Colors

#### White
```css
--color-white: #FFFFFF;
```
**Usage**: Card backgrounds, text on dark backgrounds, clean spaces

---

#### Gray Scale

**Gray 50** - #F9FAFB
```css
--color-gray-50: #F9FAFB;
```
**Usage**: Subtle backgrounds, hover states

---

**Gray 100** - #F3F4F6
```css
--color-gray-100: #F3F4F6;
```
**Usage**: Secondary backgrounds, borders

---

**Gray 200** - #E5E7EB
```css
--color-gray-200: #E5E7EB;
```
**Usage**: Borders, dividers, inactive states

---

**Gray 300** - #D1D5DB
```css
--color-gray-300: #D1D5DB;
```
**Usage**: Input borders, disabled states

---

**Gray 400** - #9CA3AF
```css
--color-gray-400: #9CA3AF;
```
**Usage**: Placeholder text, disabled text

---

**Gray 500** - #6B7280
```css
--color-gray-500: #6B7280;
```
**Usage**: Secondary text, captions

---

**Gray 600** - #4B5563
```css
--color-gray-600: #4B5563;
```
**Usage**: Body text, descriptions

---

**Gray 700** - #374151
```css
--color-gray-700: #374151;
```
**Usage**: Strong text, labels

---

**Gray 800** - #1F2937
```css
--color-gray-800: #1F2937;
```
**Usage**: Headings, important text

---

**Gray 900** - #111827
```css
--color-gray-900: #111827;
```
**Usage**: Titles, strongest text

---

### Semantic Colors

#### Success - #10B981
```css
--color-success: #10B981;
```
**Usage**: Success messages, positive states, completed actions

---

#### Warning - #F59E0B
```css
--color-warning: #F59E0B;
```
**Usage**: Warning messages, pending states, caution indicators

---

#### Error - #EF4444
```css
--color-error: #EF4444;
```
**Usage**: Error messages, destructive actions, alerts

---

#### Info - #3B82F6
```css
--color-info: #3B82F6;
```
**Usage**: Information messages, helpful tips, notices

---

## 🌈 Gradients

### Primary Gradient
```css
--bg-gradient-primary: linear-gradient(
  135deg,
  var(--color-green) 0%,
  var(--color-blue) 50%,
  var(--color-purple) 100%
);
```
**Usage**: 
- Stat card backgrounds
- Progress bars
- Match badges
- Accent bars
- Logo elements

**Visual**: Green → Blue → Purple at 135° angle

---

### Light Background Gradient
```css
--bg-gradient-light: linear-gradient(
  135deg,
  #E0E7FF 0%,
  #DBEAFE 50%,
  #E0F2FE 100%
);
```
**Usage**:
- Main page background
- Large section backgrounds

**Visual**: Light indigo → Light blue → Light cyan

---

## 🎯 Color Usage Examples

### Navigation
- **Active Item Background**: `var(--color-blue)`
- **Active Item Text**: `var(--color-white)`
- **Inactive Item Text**: `var(--color-gray-600)`
- **Hover Background**: `var(--color-gray-50)`

### Buttons
- **Primary Background**: `var(--color-blue)`
- **Primary Hover**: `var(--color-purple)`
- **Primary Text**: `var(--color-white)`
- **Secondary Border**: `var(--color-blue)`
- **Secondary Text**: `var(--color-blue)`

### Cards
- **Background**: `var(--color-white)`
- **Border**: `var(--color-gray-200)`
- **Hover Border**: `var(--color-blue)`
- **Shadow**: `var(--shadow-md)`

### Tags/Badges
- **Type Tag**: `rgba(79, 70, 229, 0.1)` background, `var(--color-purple)` text
- **Category Tag**: `rgba(30, 54, 225, 0.1)` background, `var(--color-blue)` text
- **State Tag**: `rgba(2, 117, 70, 0.1)` background, `var(--color-green)` text
- **Score Badge**: `var(--bg-gradient-primary)` background, white text

### Text Hierarchy
- **Page Titles**: `var(--color-gray-900)`, 2rem, 700 weight
- **Section Headers**: `var(--color-gray-900)`, 1.5rem, 700 weight
- **Card Titles**: `var(--color-gray-900)`, 1.125rem, 700 weight
- **Body Text**: `var(--color-gray-600)`, 0.9375rem, 400 weight
- **Captions**: `var(--color-gray-500)`, 0.875rem, 400 weight

### Forms
- **Label**: `var(--color-gray-700)`
- **Input Border**: `var(--color-gray-300)`
- **Input Focus**: `var(--color-blue)`
- **Input Text**: `var(--color-gray-900)`
- **Placeholder**: `var(--color-gray-400)`

---

## 🔍 Color Contrast Ratios

### WCAG AA Compliance

✅ **Passed Combinations**:
- White text on Blue (#1E36E1): 7.2:1
- White text on Purple (#4F46E5): 5.8:1
- White text on Green (#027546): 6.5:1
- Gray-900 on White: 15.3:1
- Gray-800 on White: 12.6:1
- Gray-700 on White: 10.1:1
- Gray-600 on White: 7.3:1

⚠️ **Use with Caution** (minimum size 18pt+):
- Gray-500 on White: 4.5:1
- Gray-400 on White: 3.1:1

❌ **Avoid**:
- Gray-300 on White: 1.9:1
- Gray-200 on White: 1.3:1

---

## 🎨 Color Customization

### How to Change Brand Colors

1. **Edit Primary Colors** in `src/index.css`:
```css
:root {
  --color-green: #YOUR_GREEN;
  --color-blue: #YOUR_BLUE;
  --color-purple: #YOUR_PURPLE;
}
```

2. **Update Gradient** (if needed):
```css
:root {
  --bg-gradient-primary: linear-gradient(
    135deg,
    var(--color-green) 0%,
    var(--color-blue) 50%,
    var(--color-purple) 100%
  );
}
```

3. **Test Contrast**: Ensure text readability with new colors
4. **Update Documentation**: Keep this file in sync

---

## 💡 Color Psychology

### Why These Colors?

**Green (#027546)**
- Represents growth, opportunity, success
- Associated with education and development
- Conveys trust and stability

**Blue (#1E36E1)**
- Professional and trustworthy
- Associated with knowledge and learning
- Creates calm, focused environment

**Purple (#4F46E5)**
- Modern and innovative
- Represents ambition and creativity
- Adds visual interest

### Combined Effect
The gradient creates:
- Visual hierarchy
- Brand recognition
- Modern, professional feel
- Energetic yet trustworthy atmosphere

---

## 🖼️ Visual Examples

### Dashboard Header
```
Background: var(--color-blue)
Text: var(--color-white)
Button: var(--color-white) bg, var(--color-blue) text
```

### Stat Card
```
Background: var(--color-white)
Border: 2px transparent → var(--color-blue) on hover
Text: var(--color-gray-900)
Accent: var(--bg-gradient-primary)
```

### Scholarship Card
```
Background: var(--color-white)
Top Bar: var(--bg-gradient-primary) (on hover)
Title: var(--color-gray-900)
Description: var(--color-gray-600)
Tags: Colored backgrounds (10% opacity)
Badge: var(--bg-gradient-primary)
```

### Sidebar
```
Background: var(--color-white)
Active Item: var(--color-blue)
Inactive Text: var(--color-gray-600)
Avatar: var(--bg-gradient-primary)
```

---

## 📝 Color Naming Convention

Format: `--color-[name]-[shade]`

Examples:
- `--color-blue` (main brand blue)
- `--color-gray-500` (medium gray)
- `--color-success` (semantic green)

For gradients: `--bg-gradient-[name]`

---

## 🔄 Dark Mode Colors (Future)

When implementing dark mode, consider:

```css
:root[data-theme='dark'] {
  --bg-primary: #0f172a;
  --bg-secondary: #1e293b;
  --text-primary: #f1f5f9;
  --text-secondary: #94a3b8;
  /* Adjust other colors for dark background */
}
```

---

**Last Updated**: December 7, 2026
**Version**: 2.0.0
