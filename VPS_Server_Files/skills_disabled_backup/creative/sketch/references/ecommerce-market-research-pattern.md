# E-commerce Market Research → Design Variants Pattern

## When to Use
User requests website design for a business/brand but provides minimal design direction. They want you to research competitors and create informed variants rather than generic mockups.

## Workflow

### 1. Research Phase (via delegate_task)
```
delegate_task(
  context: "Business context: user's industry, target market, location",
  goal: "Research 10-15 leading competitors in [industry]. Analyze web design trends, UX patterns, positioning strategies. Create design guidelines for [user's specific market/location]",
  toolsets: ["web", "file"]
)
```

**Output artifacts to expect:**
- `[industry]_brands_website_analysis.md` - Competitive analysis
- `[user]_website_guide.md` - Localized strategy recommendations  
- `design_inspiration_board.md` - Technical implementation details

### 2. Variant Positioning (E-commerce Specific)
Instead of generic density/aesthetic axes, use **business positioning axes**:

- **Luxury Minimal** (Hermès/Chanel approach): Premium pricing, prestige focus
- **Social-First Bold** (Instagram/Gen-Z): Viral potential, accessibility  
- **Artisan/Local** (Heritage craft): Differentiation through local story

### 3. Brand Persona Integration
Each variant gets a **distinct brand name and personality**:
```
Luxury: Classical names (ELARA, NOVA) + sophisticated copy
Social: Modern names (LUNA, VIBE) + energetic copy  
Local: Cultural names (İZEL, regional references) + heritage copy
```

### 4. Market Localization
Incorporate specific market insights from research:
- Currency (₺ for Turkey, local payment methods)
- Cultural references (İzmir in this case)
- Local competitors' weak points
- Regional design preferences

## Success Metrics
- Each variant serves a different customer segment
- Pricing ranges reflect positioning (₺1.6k vs ₺4k+ spread)
- Copy/content matches target demographic
- Visual design reinforces brand positioning

## Common Pitfalls
- Generic variants that only differ in color
- Ignoring local market research insights  
- Brand names that don't match positioning
- Missing business model implications (subscription vs one-time, etc.)