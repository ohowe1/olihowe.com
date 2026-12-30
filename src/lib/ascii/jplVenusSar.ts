import rawFrames from './jplVenusSar.txt?raw';
import { parseFrames } from './parseFrames';
import type { AsciiAnimationDef } from './types';

export const jplVenusSar: AsciiAnimationDef = {
	label: 'ASCII animation of a SAR satellite orbiting Venus and scanning the surface',
	fps: 10,
	frames: parseFrames(rawFrames)
};
