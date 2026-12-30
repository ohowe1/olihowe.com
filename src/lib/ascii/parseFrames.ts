/**
 * Parses a plain-text ASCII animation file into an array of frame strings.
 * Frames are separated by a line containing only `---`.
 */
export function parseFrames(raw: string): string[] {
	return raw
		.replace(/\r\n/g, '\n')
		.split(/^---$/m)
		.map((block) => block.replace(/^\n+|\n+$/g, ''))
		.filter(Boolean);
}
