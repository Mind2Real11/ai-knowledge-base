# Raw Sources (`raw/`)

Immutable dropzone for unedited reference materials (the read-only layer in the Karpathy LLM Wiki architecture):

- Technical papers, datasheets, regulatory/market briefs, and architecture references
- Raw hardware/ROS 2 debugging logs and protocol captures
- Exported transcripts or research notes

## Operating Rule
AI agents treat `raw/` as read-only ground truth: extract, synthesize, and cross-link insights into `wiki/` without altering or deleting original files here.
