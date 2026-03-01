# Media Extraction Patterns

JavaScript patterns for extracting images, videos, and other media from websites using Playwright.

## Basic Image Extraction

### All Images with Details
```javascript
Array.from(document.querySelectorAll('img')).map(img => ({
  src: img.src,
  alt: img.alt,
  width: img.naturalWidth,
  height: img.naturalHeight,
  srcset: img.srcset || null
}))
```

### Unique Image URLs Only
```javascript
[...new Set(
  Array.from(document.querySelectorAll('img'))
    .map(img => img.src)
    .filter(src => src && src.startsWith('http'))
)]
```

### High Resolution Images (min 800px width)
```javascript
Array.from(document.querySelectorAll('img'))
  .filter(img => img.naturalWidth >= 800)
  .map(img => ({
    src: img.src,
    size: `${img.naturalWidth}x${img.naturalHeight}`
  }))
```

## Srcset Extraction

### Extract All Srcset Variations
```javascript
Array.from(document.querySelectorAll('img[srcset]')).map(img => {
  const srcset = img.srcset.split(',').map(src => {
    const [url, size] = src.trim().split(' ');
    return { url: url.trim(), size: size?.trim() };
  });
  return {
    default: img.src,
    variants: srcset
  };
})
```

### Get Largest Srcset Image
```javascript
Array.from(document.querySelectorAll('img[srcset]')).map(img => {
  const srcset = img.srcset.split(',');
  const largest = srcset[srcset.length - 1].trim().split(' ')[0];
  return largest;
})
```

## Video Extraction

### All Video Sources
```javascript
Array.from(document.querySelectorAll('video source, video')).map(v => ({
  src: v.src || v.currentSrc,
  type: v.type,
  poster: v.poster || null
}))
```

### Video with Poster Images
```javascript
Array.from(document.querySelectorAll('video[poster]')).map(video => ({
  video: video.src || video.currentSrc,
  poster: video.poster,
  width: video.videoWidth,
  height: video.videoHeight
}))
```

## Background Image Extraction

### All Background Images
```javascript
Array.from(document.querySelectorAll('*'))
  .map(el => {
    const bg = getComputedStyle(el).backgroundImage;
    if (bg && bg !== 'none') {
      const match = bg.match(/url\(['"]?([^'"]+)['"]?\)/);
      return match ? match[1] : null;
    }
    return null;
  })
  .filter(Boolean)
```

### Unique Background Images
```javascript
[...new Set(
  Array.from(document.querySelectorAll('*'))
    .map(el => {
      const bg = getComputedStyle(el).backgroundImage;
      if (bg && bg !== 'none') {
        const match = bg.match(/url\(['"]?([^'"]+)['"]?\)/);
        return match ? match[1] : null;
      }
      return null;
    })
    .filter(Boolean)
)]
```

### Hero Section Backgrounds
```javascript
Array.from(document.querySelectorAll('header, .hero, section:first-child, [class*="hero"]'))
  .map(el => {
    const bg = getComputedStyle(el).backgroundImage;
    if (bg && bg !== 'none') {
      const match = bg.match(/url\(['"]?([^'"]+)['"]?\)/);
      return match ? match[1] : null;
    }
    return null;
  })
  .filter(Boolean)
```

## Picture Element Extraction

### All Picture Sources
```javascript
Array.from(document.querySelectorAll('picture')).map(picture => ({
  sources: Array.from(picture.querySelectorAll('source')).map(s => ({
    srcset: s.srcset,
    media: s.media,
    type: s.type
  })),
  fallback: picture.querySelector('img')?.src
}))
```

## SVG Extraction

### Inline SVG Elements
```javascript
Array.from(document.querySelectorAll('svg')).map((svg, i) => ({
  id: svg.id || `svg-${i}`,
  viewBox: svg.getAttribute('viewBox'),
  width: svg.getAttribute('width'),
  height: svg.getAttribute('height'),
  outerHTML: svg.outerHTML
}))
```

### SVG Image Links
```javascript
Array.from(document.querySelectorAll('img[src$=".svg"]')).map(img => img.src)
```

## Categorized Extraction

### Extract All Media by Type
```javascript
{
  images: Array.from(document.querySelectorAll('img')).map(img => img.src),

  videos: Array.from(document.querySelectorAll('video source, video'))
    .map(v => v.src || v.currentSrc)
    .filter(Boolean),

  backgrounds: [...new Set(
    Array.from(document.querySelectorAll('*'))
      .map(el => {
        const bg = getComputedStyle(el).backgroundImage;
        if (bg && bg !== 'none') {
          const match = bg.match(/url\(['"]?([^'"]+)['"]?\)/);
          return match ? match[1] : null;
        }
        return null;
      })
      .filter(Boolean)
  )],

  svgs: Array.from(document.querySelectorAll('img[src$=".svg"]')).map(img => img.src)
}
```

## Section-Specific Extraction

### Hero Section Media
```javascript
{
  selector: 'header, .hero, section:first-of-type',
  images: Array.from(document.querySelectorAll('header img, .hero img, section:first-of-type img'))
    .map(img => img.src),
  background: getComputedStyle(document.querySelector('header, .hero, section:first-of-type'))
    .backgroundImage.match(/url\(['"]?([^'"]+)['"]?\)/)?.[1]
}
```

### Gallery/Portfolio Images
```javascript
Array.from(document.querySelectorAll('[class*="gallery"] img, [class*="portfolio"] img, [class*="grid"] img'))
  .map(img => ({
    src: img.src,
    thumb: img.src.includes('thumb') || img.width < 500,
    full: img.getAttribute('data-full') || img.src
  }))
```

### Logo Extraction
```javascript
Array.from(document.querySelectorAll('[class*="logo"] img, [id*="logo"] img, img[alt*="logo"]'))
  .map(img => ({
    src: img.src,
    alt: img.alt,
    location: img.closest('header') ? 'header' : 'other'
  }))
```

## Advanced Patterns

### Lazy-Loaded Images
```javascript
// Trigger lazy loading first
window.scrollTo(0, document.body.scrollHeight);
await new Promise(r => setTimeout(r, 2000));

// Then extract
Array.from(document.querySelectorAll('img')).map(img => ({
  src: img.src || img.dataset.src || img.getAttribute('data-lazy-src'),
  loaded: !!img.complete && img.naturalHeight !== 0
}))
```

### Image with Data Attributes
```javascript
Array.from(document.querySelectorAll('img[data-src], img[data-original]')).map(img => ({
  current: img.src,
  original: img.dataset.src || img.dataset.original || img.getAttribute('data-original'),
  alt: img.alt
}))
```

### Responsive Images (all sizes)
```javascript
Array.from(document.querySelectorAll('img[srcset], picture')).map(el => {
  if (el.tagName === 'IMG') {
    return {
      type: 'img',
      default: el.src,
      srcset: el.srcset.split(',').map(s => s.trim().split(' ')[0])
    };
  } else {
    return {
      type: 'picture',
      sources: Array.from(el.querySelectorAll('source'))
        .map(s => s.srcset.split(',').map(src => src.trim().split(' ')[0]))
        .flat(),
      fallback: el.querySelector('img')?.src
    };
  }
})
```

## Usage with Playwright

### Execute in Playwright
```javascript
// Use browser_evaluate tool
// Copy any pattern above and paste into the function parameter

// Example:
await page.evaluate(() => {
  // Paste extraction pattern here
  return Array.from(document.querySelectorAll('img')).map(img => img.src);
});
```

### Multi-Page Extraction
```javascript
// For extracting from multiple pages
const pages = ['/about', '/services', '/portfolio', '/contact'];
const allMedia = {};

for (const page of pages) {
  await navigate(baseUrl + page);
  allMedia[page] = await evaluate(() => {
    // Extraction pattern here
  });
}
```

## Deduplication

### Remove Duplicate URLs
```javascript
const allImages = [...extracted URLs...];
const unique = [...new Set(allImages)];
```

### Remove Small Images (likely icons)
```javascript
const filtered = allImages.filter(img => {
  const imgEl = document.querySelector(`img[src="${img}"]`);
  return imgEl && imgEl.naturalWidth >= 400 && imgEl.naturalHeight >= 300;
});
```

### Remove Data URIs
```javascript
const httpOnly = allImages.filter(src =>
  src && (src.startsWith('http://') || src.startsWith('https://'))
);
```

## Best Practices

1. **Always deduplicate** - Use `[...new Set(array)]` to remove duplicates
2. **Filter data URIs** - Check for `http://` or `https://` protocols
3. **Handle lazy loading** - Scroll and wait before extracting
4. **Check naturalWidth** - Filter out small icons/spacer images
5. **Absolute URLs only** - Convert relative URLs to absolute
6. **Handle errors** - Use try-catch for getComputedStyle
7. **Wait for images** - Check `img.complete` and `naturalHeight !== 0`
