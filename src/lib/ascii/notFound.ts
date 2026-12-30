import rawFrames from './notFound.txt?raw';
import { parseFrames } from './parseFrames';
import type { AsciiAnimationDef } from './types';

export const notFound: AsciiAnimationDef = {
	label: 'ASCII animation showing 404 with a small satellite searching above it',
	fps: 8,
	frames: parseFrames(rawFrames)
};
