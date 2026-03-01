---
name: website-redesign
description: "Comprehensive workflow for extracting media from existing websites and redesigning them using stock photos, AI-generated images, and batch download tools. Use when the user wants to: (1) Extract images/videos from a client's existing website, (2) Redesign a website and needs to gather/reuse existing assets, (3) Build a complete asset package combining scraped media with new stock photos/icons, (4) Download and optimize multiple images in batch, or (5) Create custom icons and graphics for website projects."
---

# Website Redesign Workflow

## Overview

This skill combines Playwright (web scraping), MCP Image Downloader (batch downloads), Unsplash/Pexels (stock photos), Freepik (icons/vectors), and Nano Banana Pro (AI generation) to streamline website redesign projects. It extracts existing media, sources new assets, and organizes everything for efficient redesign workflows.

## Workflow Decision Tree

**Choose your workflow based on the task:**

1. **Full Website Redesign** → Extract existing media + source new assets → Use Complete Redesign Workflow
2. **Asset Extraction Only** → Just need existing images/videos → Use Media Extraction Workflow
3. **New Asset Sourcing** → Need stock photos, icons, or custom graphics → Use Asset Sourcing Workflow
4. **Batch Image Processing** → Have URLs, need downloads + optimization → Use Batch Download Workflow

## Complete Redesign Workflow

Use this workflow when redesigning a client's website and need both existing and new assets.

### Step 1: Extract Existing Media

Use **Playwright** to navigate and extract all media from the current site:

**Example prompt:**
```
"Go to https://client-website.com and extract:
- All image URLs from <img> tags
- All video sources from <video> tags
- CSS background images
- srcset variations"
```

**Playwright actions:**
1. Navigate to the URL
2. Use browser snapshot to see page structure
3. Use evaluate tool to run JavaScript and extract:
   - `document.querySelectorAll('img')` for images
   - `document.querySelectorAll('video source')` for videos
   - `getComputedStyle()` for background images
4. Return organized list of URLs by type

**Output:** Categorized list of media URLs

### Step 2: Download and Organize

Use **MCP Image Downloader** to batch download extracted media:

**Example prompt:**
```
"Download all these images in batch:
- Max 10 concurrent downloads
- Resize to 1200px max width
- Compress to 85% quality
- Save to project/assets/original/"
```

**Available tools:**
- `download_image` - Single image download
- `download_images_batch` - Bulk download with progress tracking
- `optimize_image` - Resize and compress

**Best practices:**
- Set concurrency 3-5 for stability, 10 for speed
- Use 85% quality for web optimization
- Organize by type (hero-images/, icons/, backgrounds/)

### Step 3: Source New Assets

Combine multiple services based on needs:

#### Stock Photos

**Unsplash** for professional photography:
```
"Find 5 hero images from Unsplash - modern tech workspace, clean aesthetic"
```

**Pexels** for videos and alternative photos:
```
"Find background videos from Pexels - abstract tech animations"
```

#### Icons and Vectors

**Freepik** for pre-made icons:
```
"Search Freepik for social media icons - flat design, modern style"
```

**Nano Banana Pro** for custom icons:
```
"Generate 8 feature icons with Nano Banana Pro:
- Speed (lightning bolt)
- Security (shield)
- Collaboration (people)
- Analytics (chart)
Use consistent flat design style, blue/purple gradient"
```

### Step 4: Batch Download New Assets

Download all sourced assets using Image Downloader:

```
"Download all images from Unsplash/Pexels/Freepik:
- Convert to WebP format
- Optimize for web
- Save to project/assets/new/[category]/"
```

### Step 5: Generate Custom Graphics

Use **Nano Banana Pro** for unique assets:

```
"Generate with Nano Banana Pro:
1. Hero image with text 'Transform Your Business'
2. App icon for the brand
3. Custom illustration for about section"
```

## Media Extraction Workflow

For extracting media from existing websites without redesign.

### Single Page Extraction

```
"Extract all images and videos from https://example.com"
```

1. Navigate with Playwright
2. Run extraction script (see references/extraction_patterns.md)
3. Return categorized URLs

### Multi-Page Extraction

```
"Extract media from these 5 pages on client-site.com:
- Homepage
- About
- Services
- Portfolio
- Contact"
```

1. Loop through pages with Playwright
2. Extract media from each
3. Deduplicate URLs
4. Batch download all unique assets

## Asset Sourcing Workflow

For building asset packages without scraping existing sites.

### Landing Page Asset Package

**Typical request:**
```
"Build complete asset package for SaaS landing page:
- Hero image (tech/modern)
- 6 feature icons
- Team photos (3-4 people)
- Social media icons
- Background patterns"
```

**Execution:**
1. **Hero**: Search Unsplash for high-quality match
2. **Feature icons**: Generate with Nano Banana Pro for consistency
3. **Team photos**: Search Pexels for diverse professionals
4. **Social icons**: Get from Freepik (ready-made)
5. **Patterns**: Generate with Nano Banana Pro or find on Freepik
6. **Batch download**: Use Image Downloader to save all

### Mobile App Asset Package

```
"Build assets for fitness app:
- App icon
- 20 interface icons (workout, nutrition, tracking, etc.)
- Hero images for store listing
- Screenshot backgrounds"
```

1. **App icon**: Nano Banana Pro with specific brand guidelines
2. **Interface icons**: Nano Banana Pro batch generation (consistent style)
3. **Hero images**: Pexels fitness photography
4. **Backgrounds**: Unsplash or generated patterns

## Batch Download Workflow

For processing lists of image URLs.

### Basic Batch Download

```
"Download these 30 image URLs and optimize for web"
```

Use `download_images_batch` with:
- URLs array
- Output directory
- Optimization settings (size, quality, format)
- Concurrency level

### Advanced Optimization

```
"Download and process these images:
- Resize to max 1920x1080
- Convert to WebP
- Compress to 80% quality
- Generate thumbnails (400x300)
- Add to project/assets/"
```

## MCP Tool Reference

Quick reference for available tools. See [references/mcp_tools.md](references/mcp_tools.md) for detailed capabilities.

### Playwright
- Navigate to URLs
- Extract page content
- Run JavaScript for data extraction
- Take screenshots
- Handle dynamic content

### Image Downloader
- Single/batch downloads
- Image optimization (resize, compress)
- Format conversion
- Progress tracking
- Concurrent downloads

### Unsplash
- Search professional stock photos
- Multiple size options
- Automatic attribution
- High-quality imagery

### Pexels
- Stock photos and videos
- Free commercial use
- Diverse content library

### Freepik
- Icons and vectors
- AI image generation (Mystic)
- Pre-made design elements

### Nano Banana Pro
- Custom AI image generation
- Icon generation (batch with consistent style)
- Images with text rendering
- 4K quality output

## Best Practices

### Organization
- Create clear folder structure: `assets/[original|new]/[images|videos|icons]/`
- Name files descriptively: `hero-homepage.jpg`, `icon-feature-speed.svg`
- Keep source URLs in a reference file for attribution

### Optimization
- **Hero images**: 1920x1080, 85% quality, WebP
- **Feature images**: 1200x800, 85% quality, WebP
- **Icons**: 512x512 PNG or SVG
- **Thumbnails**: 400x300, 80% quality

### Attribution
- Always include attribution for stock photos (Unsplash, Pexels)
- Save attribution info with downloaded assets
- Create attribution.md file with all credits

### Batch Processing
- Start with 3 concurrent downloads, increase to 10 if stable
- Process in batches of 20-30 for better progress tracking
- Set timeouts to 30 seconds per image

## Common Patterns

### Pattern 1: Clone and Redesign
Extract everything from old site, source new hero images, combine assets.

### Pattern 2: Build from Scratch
No existing site - build complete asset library from stock + AI generation.

### Pattern 3: Refresh Existing
Keep most assets, replace specific sections (new hero, updated icons).

### Pattern 4: Multi-Brand
Extract assets from multiple reference sites, combine best elements.

For detailed examples of each pattern, see [references/workflow_examples.md](references/workflow_examples.md).
