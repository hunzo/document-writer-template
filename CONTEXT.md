# Project Context

## Project

- Project name: `{{PROJECT_NAME}}`
- Organization: `{{ORGANIZATION_NAME}}`
- Document type: `{{DOCUMENT_TYPE}}`
- Main framework: `{{FRAMEWORK_OR_STANDARD}}`

## Standards

- Language: ภาษาไทยทางการ
- Structure: 5 chapters + bibliography + appendix
- Source files: `draft/`
- Rendered files: `render/`
- Image path in rendered output: `./photo/<filename>`

## Completed Tasks

1. Initial project setup
    - Created draft structure
    - Created render pipeline
    - Created agent instructions

## Current File Structure

- `AGENTS.md`: Agent instructions
- `CONTEXT.md`: Project memory
- `instruction/project-instruction.md`: Project-specific standard
- `draft/`: Markdown source files
- `render/combined_manual.md`: Rebuilt document
- `render/photo/`: Rendered diagrams and copied images
- `tools/`: Build and export scripts

## Decisions

- Edit `draft/` first.
- Use `source-materials/` as the starting point when the topic is new or unstructured.
- Rebuild `render/combined_manual.md` from `draft/`.
- Use `pythainlp` for Thai sentence review when preparing DOCX output.

## Next Steps

- Fill project-specific content in `draft/`
- Add bibliography entries
- Add appendix assets
- Rebuild and export DOCX
