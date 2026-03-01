# MCP Tools - Detailed Capabilities

Complete reference for all MCP tools used in website redesign workflows.

## Playwright (Web Scraping & Automation)

**Already installed** - Browser automation for extracting media and content.

### Core Capabilities
- Navigate to any URL
- Take screenshots (full page or element-specific)
- Extract page content (accessibility snapshot)
- Run JavaScript in browser context
- Handle dynamic/JavaScript-rendered content
- Interact with page elements (click, type, etc.)

### Media Extraction Techniques

#### Extract All Images
```javascript
// Use browser_evaluate tool
Array.from(document.querySelectorAll('img')).map(img => ({
  src: img.src,
  alt: img.alt,
  width: img.naturalWidth,
  height: img.naturalHeight
}))
```

#### Extract Video Sources
```javascript
Array.from(document.querySelectorAll('video source, video')).map(v => ({
  src: v.src || v.currentSrc,
  type: v.type
}))
```

#### Extract Background Images
```javascript
Array.from(document.querySelectorAll('*')).map(el => {
  const bg = getComputedStyle(el).backgroundImage;
  if (bg && bg !== 'none') {
    return bg.match(/url\(['"]?([^'"]+)['"]?\)/)?.[1];
  }
}).filter(Boolean)
```

### Best Practices
- Use browser_snapshot first to understand page structure
- Run JavaScript with browser_evaluate for data extraction
- Handle pagination for multi-page extraction
- Set appropriate timeouts for slow-loading sites

---

## MCP Image Downloader (Batch Downloads & Optimization)

**Recently installed** - Batch download and optimize images with progress tracking.

### Available Tools

#### download_image
Download single image from URL.

**Parameters:**
- `url` - Image URL
- `outputPath` - Destination file path

**Example:**
```json
{
  "url": "https://example.com/image.jpg",
  "outputPath": "/project/assets/hero.jpg"
}
```

#### download_images_batch
Batch download multiple images with progress tracking.

**Parameters:**
- `urls` - Array of image URLs
- `outputDir` - Destination directory
- `concurrency` - Parallel downloads (1-10, default: 3)
- `options` - Optimization settings

**Example:**
```json
{
  "urls": ["https://example.com/1.jpg", "https://example.com/2.jpg"],
  "outputDir": "/project/assets/images/",
  "concurrency": 5,
  "options": {
    "maxWidth": 1200,
    "quality": 85,
    "format": "webp"
  }
}
```

#### optimize_image
Resize and compress existing image.

**Parameters:**
- `inputPath` - Source image
- `outputPath` - Destination
- `width` - Max width (optional)
- `height` - Max height (optional)
- `quality` - Compression 1-100 (optional)

### Optimization Settings

**Format Support:**
- JPEG - Good compression, photos
- PNG - Transparency, graphics
- WebP - Best compression, modern browsers

**Quality Guidelines:**
- 90-100: Minimal compression, max quality
- 80-90: Good balance for most images
- 70-80: Heavy compression, still acceptable
- Below 70: Noticeable quality loss

**Size Guidelines:**
- Hero images: 1920x1080 or 1920x1200
- Feature images: 1200x800
- Thumbnails: 400x300
- Icons: 512x512

### Progress Tracking
Batch downloads show:
- Percentage complete
- Download speed (MB/s)
- Estimated time remaining
- Success/failure per image

---

## Unsplash (Professional Stock Photos)

High-quality professional photography with proper attribution.

### Search Capabilities
- Natural language search
- Multiple image sizes available
- Photographer attribution included
- Download tracking (required by Unsplash)

### Image Sizes
- `raw` - Original full resolution
- `full` - High resolution (up to 5000px)
- `regular` - Web-optimized (1080px width)
- `small` - Preview (400px width)
- `thumb` - Thumbnail (200px width)

### Attribution Requirements
Always include photographer credit:
```html
Photo by <a href="photographer_profile_url">Photographer Name</a>
on <a href="https://unsplash.com">Unsplash</a>
```

### Best Use Cases
- Hero images
- Professional portraits
- Nature/landscape photography
- Abstract backgrounds
- High-quality product shots

---

## Pexels (Stock Photos & Videos)

Free stock photos and videos for commercial use.

### Photo Search
- Search by keywords
- Filter by orientation (landscape, portrait, square)
- Filter by size (large, medium, small)
- Color filtering

### Video Search
- HD and 4K videos
- Multiple duration options
- Preview images included
- Direct download links

### Image Sizes
- `original` - Full resolution
- `large2x` - 2x for retina displays
- `large` - Web-optimized
- `medium` - Mid-size
- `small` - Thumbnail

### Attribution
Attribution appreciated but not required. Best practice:
```html
Photo/Video by <a href="photographer_url">Photographer Name</a>
from <a href="https://www.pexels.com">Pexels</a>
```

### Best Use Cases
- Background videos
- Diverse content library
- Alternative to Unsplash
- Food photography
- Lifestyle images

---

## Freepik (Icons, Vectors, AI Images)

Design resources including icons, vectors, and AI-generated images.

### Search Categories
- Icons (SVG, PNG)
- Vector graphics
- Illustrations
- Photos
- PSD files

### Icon Features
- Multiple formats (SVG, PNG, ICO)
- Various sizes
- Color customization
- Style categories (flat, line, solid)

### AI Image Generation (Mystic)
- Text-to-image generation
- Job ID tracking
- Status polling until complete
- Custom style options

### Best Use Cases
- Social media icons
- Interface icons
- Vector illustrations
- Business graphics
- Custom AI images when stock doesn't fit

---

## Nano Banana Pro (AI Image & Icon Generation)

Google's Gemini 3 Pro Image model for custom generation.

### Key Capabilities
- **Custom icon generation** - Batch create consistent style
- **Images with text** - Properly rendered text in images
- **4K output** - High resolution
- **Batch generation** - 5-10 icons with consistent style

### Icon Generation
**Best practices:**
- Request 5-10 icons at once for style consistency
- Be specific about style (flat design, line art, solid, gradient)
- Include color palette
- Describe each icon clearly

**Example prompt:**
```
Generate 8 feature icons in flat design style:
1. Lightning bolt (speed)
2. Shield (security)
3. People (collaboration)
4. Chart (analytics)
5. Clock (time)
6. Globe (global)
7. Lock (privacy)
8. Star (quality)

Style: Flat design, blue and purple gradient, rounded, modern
Size: 512x512px
```

### Image with Text
**Perfect for:**
- Hero images with headlines
- Posters
- Social media graphics
- Marketing materials

**Example:**
```
Generate hero image with text "Build Faster":
- Modern tech workspace background
- Bold sans-serif text
- Professional color scheme (blue/white)
- 1920x1080px
```

### Best Use Cases
- Custom app icons
- Consistent icon sets (UI/features)
- Unique graphics when stock won't work
- Text-heavy designs (posters, headers)
- Brand-specific imagery

---

## Tool Selection Matrix

| Need | Best Tool | Alternative |
|------|-----------|-------------|
| Extract existing media | Playwright | - |
| Batch download | Image Downloader | - |
| Professional photos | Unsplash | Pexels |
| Videos | Pexels | - |
| Pre-made icons | Freepik | - |
| Custom icons (consistent) | Nano Banana Pro | Freepik AI |
| Images with text | Nano Banana Pro | Freepik AI |
| Generic stock | Pexels | Unsplash |
| Unique AI images | Nano Banana Pro | Freepik Mystic |

---

## Workflow Integration

### Typical Combined Usage

**Full redesign:**
1. Playwright → Extract existing media
2. Image Downloader → Download extracted media
3. Unsplash/Pexels → Source new photos
4. Nano Banana Pro → Generate custom icons
5. Freepik → Get pre-made social icons
6. Image Downloader → Batch download all new assets

**Asset package (no scraping):**
1. Unsplash → Hero images
2. Nano Banana Pro → Feature icons (batch)
3. Pexels → Team photos
4. Freepik → Social media icons
5. Image Downloader → Download and optimize all

**Quick extraction:**
1. Playwright → Extract media from site
2. Image Downloader → Download all with optimization
