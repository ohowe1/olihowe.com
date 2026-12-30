import rawFrames from './rdmaThunderbolt.txt?raw';
import { parseFrames } from './parseFrames';
import type { AsciiAnimationDef } from './types';

export const rdmaThunderbolt: AsciiAnimationDef = {
	label: 'ASCII animation of two Macs exchanging data through RDMA over Thunderbolt',
	fps: 10,
	frames: parseFrames(rawFrames)
};
