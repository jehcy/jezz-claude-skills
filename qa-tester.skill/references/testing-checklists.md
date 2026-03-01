# QA Testing Checklists

## Page Load Checklist

- [ ] Page loads without blank screen
- [ ] No JavaScript console errors
- [ ] All images load correctly
- [ ] Fonts render properly
- [ ] CSS styles applied correctly
- [ ] No layout shifts after load
- [ ] Loading states display during fetch
- [ ] Skeleton loaders visible before content

## Form Testing Checklist

- [ ] All inputs accept appropriate data types
- [ ] Required fields show validation errors
- [ ] Error messages are clear and specific
- [ ] Submit button disabled during processing
- [ ] Success feedback displayed on completion
- [ ] Form clears or redirects after submit
- [ ] Tab order is logical
- [ ] Autofocus works correctly

## Navigation Checklist

- [ ] All links work (no 404s)
- [ ] Active state shows on current page
- [ ] Back/forward browser buttons work
- [ ] Breadcrumbs update correctly
- [ ] Mobile menu opens/closes
- [ ] Dropdown menus accessible
- [ ] Keyboard navigation works

## Authentication Flow Checklist

- [ ] Login form validates credentials
- [ ] Error shows for invalid credentials
- [ ] Session persists on refresh
- [ ] Logout clears session
- [ ] Protected routes redirect when logged out
- [ ] Auth state syncs across tabs
- [ ] Remember me works if available

## API Integration Checklist

- [ ] Requests include auth headers
- [ ] Loading states during requests
- [ ] Error responses handled gracefully
- [ ] Success responses update UI
- [ ] Network failures show user-friendly message
- [ ] Retry logic works on failure
- [ ] Response data matches expected schema

## Responsive Design Checklist

### Mobile (375px)
- [ ] No horizontal scroll
- [ ] Touch targets 44px minimum
- [ ] Text readable without zoom
- [ ] Images scale correctly
- [ ] Navigation collapses to menu

### Tablet (768px)
- [ ] Layout adapts appropriately
- [ ] Sidebars collapse if needed
- [ ] Tables scroll horizontally

### Desktop (1280px+)
- [ ] Full layout displays
- [ ] Proper spacing/margins
- [ ] No content overflow

## Accessibility Checklist

- [ ] Images have alt text
- [ ] Form inputs have labels
- [ ] Color contrast sufficient
- [ ] Focus states visible
- [ ] ARIA labels present
- [ ] Skip links available
- [ ] Keyboard navigable

## Performance Checklist

- [ ] First contentful paint < 2s
- [ ] No large layout shifts
- [ ] Images optimized/lazy loaded
- [ ] No memory leaks on navigation
- [ ] Animations smooth (60fps)

## Error Handling Checklist

- [ ] 404 page displays for missing routes
- [ ] 500 errors show friendly message
- [ ] Network offline handled
- [ ] Invalid data shows validation
- [ ] Empty states display when no data
- [ ] Timeouts handled gracefully
