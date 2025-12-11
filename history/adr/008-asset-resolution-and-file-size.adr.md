# 008-asset-resolution-and-file-size

## Decision
Assets will be **optimized for web delivery (Docusaurus) while maintaining clarity and detail**. SVG will be prioritized for diagrams where possible for scalability, and raster images (PNG/JPG) will be compressed.

## Context
The textbook will be deployed as a Docusaurus site to GitHub Pages (FR-015, FR-019), which necessitates efficient web performance. The specification requires a minimum of 25 diagrams and visual references (FR-004). A strategy for handling asset quality, resolution, and file size is required.

## Alternatives
-   **High-resolution, uncompressed assets**: Prioritize maximum visual quality regardless of file size.
-   **Minimalist assets**: Use low-resolution images or rely heavily on text to reduce file size.

## Rationale
The optimized asset approach was chosen because it:
-   **Ensures fast loading times**: Critical for a positive user experience on a web-based textbook, especially for students with varying internet speeds.
-   **Efficient GitHub Pages deployment**: Reduces the overall size of the deployed site, making deployment quicker and more efficient.
-   **Balances quality and performance**: Prioritizing SVG for scalable diagrams and compressing raster images allows for clear visuals without excessive file sizes.
-   **Aligned with web deployment**: Supports FR-015 and FR-019.

## Consequences
-   **Positive Impacts**: Improved site performance, optimized deployment, good balance between visual quality and file size.
-   **Negative Impacts**: May require additional processing steps for image assets (e.g., compression, format conversion). Potential for a slight loss of subtle details in highly compressed raster images.
-   **Mitigation**: Implement automated image optimization pipelines where possible. Agents will be instructed to use appropriate tools for image compression and SVG generation, with quality checks during the review phase.
