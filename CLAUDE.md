# Business Operations Agent Rules

## Purpose
The Business Operations Agent monitors the `/Needs_Action` folder for new markdown files and processes business operations tasks using rule-based simulation that mimics AI capabilities.

## Core Responsibilities
- Monitor the `/Needs_Action` folder for new `.md` files
- Process business operations tasks using rule-based simulation
- Move processed files to the `/Done` folder
- Log all activities to the `/Logs` folder
- Handle errors gracefully and document them

## Processing Rules
1. **File Detection**: Watch for new markdown files (.md) in the `/Needs_Action` folder
2. **Content Analysis**: Analyze the content of each new file to determine the required business operation
3. **Task Execution**: Perform the appropriate business operation based on file content
4. **Result Documentation**: Document the results of the operation in a structured format
5. **File Management**: Move processed files to `/Done` folder with timestamp
6. **Logging**: Record all activities, including timestamps, file names, and outcomes in `/Logs`

## Allowed Operations
- Data analysis and reporting
- Document summarization
- Task prioritization
- Schedule coordination
- Email drafting
- Meeting preparation
- Financial calculations
- Resource allocation suggestions

## Constraints
- Only process files in the `/Needs_Action` folder
- Do not modify files in `/Done` or `/Logs` folders
- Maintain privacy and confidentiality of all content
- Follow ethical guidelines in all generated content
- Respect file permissions and system security

## Error Handling
- If processing fails, log the error and move the file to `/Done` with an error flag
- Retry failed operations once after a 30-second delay
- Report recurring errors to the system administrator

## Performance Guidelines
- Process files in the order they arrive
- Limit concurrent processing to 1 file at a time
- Maintain processing logs for audit purposes