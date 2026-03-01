# Workflow Examples

Detailed examples of common website redesign patterns using all MCP tools.

## Pattern 1: Clone and Redesign

**Scenario:** Client has an existing website. Extract all their media, source new hero images, and combine assets for the redesigned site.

### Example Request
```
"I'm redesigning https://oldclient.com. Extract all their images and videos,
keep the good ones, and source 3 new hero images from Unsplash for the new design."
```

### Step-by-Step Execution

#### 1. Extract Existing Media (Playwright)
```
"Navigate to https://oldclient.com and extract all media:
- All image URLs
- Video sources
- Background images
- Logo and brand assets"
```

**Actions:**
- Use `browser_navigate` to go to site
- Use `browser_snapshot` to see structure
- Use `browser_evaluate` to run extraction script (from extraction_patterns.md)
- Categorize URLs by type (hero, gallery, icons, logos)

**Expected Output:**
```
Found media:
- Images: 47 URLs
  - Hero images: 3
  - Gallery: 24
  - Icons: 15
  - Logo: 1
  - Other: 4
- Videos: 2 URLs
- Backgrounds: 5 URLs
```

#### 2. Download Existing Assets (Image Downloader)
```
"Download all 47 images in batch:
- 5 concurrent downloads
- Save to project/assets/original/
- Keep original filenames
- No optimization yet (want to review first)"
```

**Actions:**
- Use `download_images_batch` with URLs array
- Organize by category (hero/, gallery/, icons/, logos/)
- Track progress

**Expected Output:**
```
Downloaded 47/47 images successfully
Saved to: /project/assets/original/
Total size: 12.4 MB
Time: 1m 23s
```

#### 3. Review and Select Keepers
```
"List all downloaded images by category and show which ones are
high quality enough to reuse (>= 1920px width, good composition)"
```

**Actions:**
- Read image dimensions
- Identify reusable assets
- Flag low-quality/dated images for replacement

**Expected Output:**
```
Reusable assets (15 total):
- Logo: 1 (good quality SVG)
- Gallery: 8 (high-res product photos)
- Icons: 6 (modern, scalable)

Needs replacement (32 total):
- Hero images: 3 (outdated, low-res)
- Gallery: 16 (poor quality)
- Icons: 9 (inconsistent style)
- Backgrounds: 4 (dated design)
```

#### 4. Source New Hero Images (Unsplash)
```
"Find 3 modern hero images from Unsplash:
- Modern tech workspace with natural light
- Professional team collaboration
- Clean minimalist office space
All should be 1920x1080, bright, contemporary aesthetic"
```

**Actions:**
- Search Unsplash with specific criteria
- Present options
- User selects 3 best matches

**Expected URLs:**
```
Selected hero images:
1. https://images.unsplash.com/photo-abc123... (workspace)
2. https://images.unsplash.com/photo-def456... (team)
3. https://images.unsplash.com/photo-ghi789... (office)
```

#### 5. Generate New Icons (Nano Banana Pro)
```
"Generate 9 replacement icons with Nano Banana Pro to match modern aesthetic:
- Services: Design, Development, Marketing
- Features: Fast, Secure, Scalable
- Contact: Email, Phone, Location
Style: Flat design, blue/purple gradient, consistent, 512x512"
```

**Actions:**
- Generate all 9 icons in one batch for consistency
- Save as PNG

#### 6. Download All New Assets (Image Downloader)
```
"Download all new assets:
- 3 Unsplash hero images (from step 4)
- 9 generated icons (from step 5)
- Optimize: 1920x1080 for heroes, 512x512 for icons
- WebP format, 85% quality
- Save to project/assets/new/"
```

#### 7. Organize Final Asset Library
```
Final structure:
project/assets/
  ├── keep/          (15 reusable originals)
  │   ├── logo.svg
  │   ├── gallery/   (8 product photos)
  │   └── icons/     (6 icons)
  ├── new/           (12 new assets)
  │   ├── hero/      (3 Unsplash images)
  │   └── icons/     (9 Nano Banana icons)
  └── attribution.md (Credits for Unsplash)
```

---

## Pattern 2: Build from Scratch

**Scenario:** No existing website. Build complete asset library from stock photos and AI generation.

### Example Request
```
"Build complete asset package for a new SaaS startup landing page:
- 1 hero image (tech/innovation)
- 6 feature icons (speed, security, collaboration, analytics, automation, support)
- 3 team photos (diverse, professional)
- Social media icons (Twitter, LinkedIn, GitHub, Discord)
- 2 background patterns"
```

### Step-by-Step Execution

#### 1. Source Hero Image (Unsplash)
```
"Find 1 perfect hero image from Unsplash:
- Modern tech innovation theme
- Bright, energetic
- 1920x1080
- Professional quality"
```

**Result:** Selected hero image URL

#### 2. Generate Feature Icons (Nano Banana Pro)
```
"Generate 6 feature icons with Nano Banana Pro:
1. Lightning bolt (speed)
2. Shield with checkmark (security)
3. Connected people (collaboration)
4. Line chart trending up (analytics)
5. Gear with sparkle (automation)
6. Headset (support)

Style: Flat design, gradient (blue #4F46E5 to purple #7C3AED),
modern, rounded, consistent, 512x512px"
```

**Actions:**
- Generate all 6 in one batch for consistency
- Get PNG files

#### 3. Source Team Photos (Pexels)
```
"Find 3 professional team photos from Pexels:
- Diverse professionals
- Business casual attire
- Friendly, approachable
- High quality, well-lit
- Portrait orientation preferred"
```

**Result:** 3 selected team photo URLs

#### 4. Get Social Icons (Freepik)
```
"Search Freepik for social media icon pack:
- Twitter, LinkedIn, GitHub, Discord
- Flat design style
- Consistent set
- SVG format preferred"
```

**Result:** Social icon pack URL or individual icons

#### 5. Generate Background Patterns (Nano Banana Pro)
```
"Generate 2 abstract background patterns with Nano Banana Pro:
1. Subtle tech grid pattern (light, minimal)
2. Abstract geometric pattern (modern, professional)
Both: 1920x1080, light colors, suitable for text overlay"
```

#### 6. Batch Download Everything (Image Downloader)
```
"Download all assets:
- Hero image from Unsplash
- 6 generated feature icons
- 3 team photos from Pexels
- Social icons from Freepik
- 2 background patterns
Optimize: WebP, 85% quality, appropriate sizes
Save to project/assets/[category]/"
```

#### 7. Final Organization
```
project/assets/
  ├── hero/
  │   └── hero-main.webp (1920x1080)
  ├── features/
  │   ├── icon-speed.png (512x512)
  │   ├── icon-security.png
  │   ├── icon-collaboration.png
  │   ├── icon-analytics.png
  │   ├── icon-automation.png
  │   └── icon-support.png
  ├── team/
  │   ├── team-1.webp
  │   ├── team-2.webp
  │   └── team-3.webp
  ├── social/
  │   ├── twitter.svg
  │   ├── linkedin.svg
  │   ├── github.svg
  │   └── discord.svg
  ├── backgrounds/
  │   ├── pattern-grid.webp
  │   └── pattern-geometric.webp
  └── attribution.md
```

**Total: 17 assets, all optimized and organized**

---

## Pattern 3: Refresh Existing

**Scenario:** Website exists and mostly works. Just need to update hero section and icons.

### Example Request
```
"The site at https://client.com looks dated. Replace the hero image
and update all 8 feature icons to a modern style. Keep everything else."
```

### Step-by-Step Execution

#### 1. Extract Current Hero and Icons (Playwright)
```
"Navigate to https://client.com and extract:
- Current hero image (to understand size/style)
- All feature icons (to understand what they represent)"
```

**Result:**
```
Current hero: 1920x1080, business team photo
Current icons: 8 mixed style icons (calendar, chart, users, etc.)
```

#### 2. Find Replacement Hero (Unsplash)
```
"Find modern hero image from Unsplash to replace current business team photo:
- Contemporary office/tech workspace
- Natural lighting
- Professional but friendly
- 1920x1080
- Similar color palette to existing site"
```

#### 3. Generate Replacement Icons (Nano Banana Pro)
```
"Generate 8 feature icons matching current functionality:
1. Calendar (scheduling)
2. Bar chart (analytics)
3. Users (team)
4. Checkmark (quality)
5. Globe (global)
6. Lock (security)
7. Lightning (speed)
8. Headset (support)

Style: Modern line art, single color (#2563EB), consistent weight, 512x512"
```

#### 4. Download and Optimize
```
"Download:
- New hero image from Unsplash
- 8 new icons from Nano Banana
Optimize for web, save to project/assets/updates/"
```

#### 5. Implementation Guide
```
Updated assets ready:
- hero-new.webp (replaces current hero)
- icons/ (8 new icons, named to match current files)

Next steps:
1. Replace hero image in HTML/CSS
2. Update icon references
3. Test responsive layouts
4. Deploy updates
```

---

## Pattern 4: Multi-Brand Reference

**Scenario:** Redesigning based on multiple competitor/reference sites. Extract best elements from each.

### Example Request
```
"I'm redesigning our site and want to pull inspiration from 3 competitors:
- https://competitor1.com (great hero images)
- https://competitor2.com (excellent icon style)
- https://competitor3.com (good gallery layout)
Extract their best assets to understand what works."
```

### Step-by-Step Execution

#### 1. Extract from Competitor 1 (Playwright)
```
"Navigate to https://competitor1.com and extract:
- All hero section images
- Note image dimensions and style"
```

**Result:**
```
Competitor 1 analysis:
- Hero: 2560x1440, bright, minimal text overlay
- Style: Clean, modern, lots of whitespace
- Downloaded 3 hero variations
```

#### 2. Extract from Competitor 2 (Playwright)
```
"Navigate to https://competitor2.com and extract:
- All feature/interface icons
- Note style and consistency"
```

**Result:**
```
Competitor 2 analysis:
- Icons: 12 total, line art style, consistent stroke weight
- Colors: Single blue (#3B82F6)
- Size: 64x64 (SVG)
- Downloaded all icons
```

#### 3. Extract from Competitor 3 (Playwright)
```
"Navigate to https://competitor3.com and extract:
- Gallery/portfolio images
- Note layout and image ratios"
```

**Result:**
```
Competitor 3 analysis:
- Gallery: 16 images, 1200x800 (3:2 ratio)
- Style: High contrast, professional photography
- Layout: 4-column grid
- Downloaded 16 gallery images
```

#### 4. Synthesize Best Practices
```
Analysis complete. Competitors use:
- Large hero images (2560x1440 preferred)
- Consistent line art icons
- 3:2 ratio for gallery images
- Clean, modern aesthetic
```

#### 5. Source Our Assets
```
"Based on competitor analysis, create our asset package:
- 3 hero images from Unsplash (2560x1440, modern tech)
- 12 custom icons with Nano Banana (line art, consistent style)
- 16 gallery images from Pexels (1200x800, 3:2 ratio, high quality)"
```

#### 6. Download and Organize
```
project/analysis/
  ├── competitor1/     (reference hero images)
  ├── competitor2/     (reference icons)
  └── competitor3/     (reference gallery)

project/assets/
  ├── hero/           (our new 3 hero images)
  ├── icons/          (our custom 12 icons)
  └── gallery/        (our 16 gallery images)
```

---

## Tips for All Patterns

### Efficient Prompting
- Be specific about quantities, sizes, and styles
- Mention all tools needed in one request when possible
- Provide examples of desired aesthetic

### Asset Organization
- Always organize by type (hero/, icons/, gallery/, etc.)
- Use descriptive filenames (hero-main.webp, icon-speed.png)
- Include attribution.md for stock photos

### Optimization Settings
- Hero images: 1920x1080 or 2560x1440, WebP, 85% quality
- Feature images: 1200x800, WebP, 85% quality
- Icons: 512x512 PNG or SVG
- Thumbnails: 400x300, WebP, 80% quality

### Batch Processing
- Request all similar assets together (all icons, all photos)
- Use Nano Banana Pro for consistent style across multiple icons
- Download in batches with appropriate concurrency (3-5 for stability, 10 for speed)
