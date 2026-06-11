# UI Coding Standards

## Component Library

**ABSOLUTELY NO custom components should be created for this project.**

- **ONLY shadcn/ui components** must be used for all UI elements
- All components should be sourced from the shadcn/ui component library
- Do not create wrapper components that duplicate shadcn/ui functionality
- If a required component doesn't exist in shadcn/ui, propose adding it via shadcn/ui's customization features

## Date Formatting

Date formatting must be done via **date-fns** library.

### Date Format Standard

All dates should be formatted using the following pattern:
- `1st Sept 2026`
- `2nd Aug 2026`
- `3rd Jan 2026`
- `21st May 2026`
- `22nd March 2026`
- `23rd November 2026`

### Implementation

Use date-fns format function with ordinal suffixes:

```javascript
import { format } from 'date-fns';

const formatDateWithOrdinal = (date) => {
  return format(date, "do MMM yyyy");
};
```

## Component Usage Guidelines

1. Import components directly from shadcn/ui
2. Customize styling via provided props and CSS classes
3. Do not override component internals
4. Follow shadcn/ui accessibility standards
5. Use Tailwind CSS classes for any additional styling needs

## Prohibited Practices

- ❌ Creating custom UI components
- ❌ Building wrapper components that hide shadcn/ui
- ❌ Using other UI libraries alongside shadcn/ui
- ❌ Custom date formatting without date-fns
- ❌ Direct DOM manipulation for UI updates
