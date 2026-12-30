import rawFrames from './fsaeCar.txt?raw';
import { parseFrames } from './parseFrames';
import type { AsciiAnimationDef } from './types';

export const fsaeCar: AsciiAnimationDef = {
	label: 'ASCII animation of a Formula SAE car braking to a stop and speeding off',
	fps: 10,
	frames: parseFrames(rawFrames)
};
